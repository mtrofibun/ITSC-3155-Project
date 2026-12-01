from decimal import Decimal


# ---------- helpers ----------

def make_item(client, name="Turkey Sandwich", price=10.00, **flags):
    body = {"name": name, "description": "test item", "price": price,
            "calories": 300, "category": "sandwich", **flags}
    response = client.post("/menuitems/", json=body)
    assert response.status_code == 200, response.text
    return response.json()


def order_body(item_id, quantity=2, order_type="takeout", address=None,
               promo_code=None, phone="704-555-0101"):
    return {
        "customer_name": "Test Guest",
        "customer_phone": phone,
        "customer_address": address,
        "order_type": order_type,
        "items": [{"menu_item_id": item_id, "quantity": quantity}],
        "promo_code": promo_code,
    }


def place_order(client, item_id, **kwargs):
    response = client.post("/orders/", json=order_body(item_id, **kwargs))
    assert response.status_code == 200, response.text
    return response.json()


def make_promo(client, code, expires):
    response = client.post("/promotions/", json={
        "code": code, "discount_percent": 10, "expiration_date": expires})
    assert response.status_code == 200, response.text


# ---------- menu items (1.1, 2.5) ----------

def test_menu_search_filters_by_dietary_flag(client):
    make_item(client, name="Vegan Bowl", is_vegetarian=True, is_vegan=True)
    make_item(client, name="Ham Sandwich")

    response = client.get("/menuitems/search", params={"vegan": True})

    assert response.status_code == 200
    names = [item["name"] for item in response.json()]
    assert names == ["Vegan Bowl"]


# ---------- guest orders (2.1, 2.3) ----------

def test_guest_order_calculates_subtotal_and_total(client):
    item = make_item(client, price=10.00)

    order = place_order(client, item["id"], quantity=2)

    assert Decimal(order["subtotal"]) == Decimal("20.00")
    assert Decimal(order["discount"]) == Decimal("0.00")
    assert Decimal(order["total_price"]) == Decimal("20.00")
    assert Decimal(order["order_details"][0]["unit_price"]) == Decimal("10.00")
    assert order["tracking_number"]


def test_delivery_order_requires_address(client):
    item = make_item(client)

    response = client.post("/orders/", json=order_body(
        item["id"], order_type="delivery", address=None))

    assert response.status_code == 400
    assert "address" in response.json()["detail"].lower()


def test_same_phone_number_reuses_customer(client):
    item = make_item(client)

    first = place_order(client, item["id"])
    second = place_order(client, item["id"])

    assert first["customer_id"] == second["customer_id"]


# ---------- promo codes (2.7) ----------

def test_valid_promo_code_applies_discount(client):
    item = make_item(client, price=10.00)
    make_promo(client, "FIRST10", "2099-12-31T23:59:59")

    order = place_order(client, item["id"], quantity=2, promo_code="FIRST10")

    assert Decimal(order["discount"]) == Decimal("2.00")
    assert Decimal(order["total_price"]) == Decimal("18.00")


def test_expired_promo_code_is_rejected(client):
    item = make_item(client)
    make_promo(client, "OLD20", "2020-01-01T00:00:00")

    response = client.post("/orders/", json=order_body(
        item["id"], promo_code="OLD20"))

    assert response.status_code == 400
    assert "expired" in response.json()["detail"].lower()


# ---------- tracking and status (2.4) ----------

def test_track_order_and_update_status(client):
    item = make_item(client)
    order = place_order(client, item["id"])

    tracked = client.get(f"/orders/track/{order['tracking_number']}")
    assert tracked.status_code == 200
    assert tracked.json()["status"] == "Pending"

    updated = client.put(f"/orders/{order['id']}/status",
                         json={"status": "preparing"})
    assert updated.status_code == 200
    assert updated.json()["status"] == "Preparing"


def test_takeout_order_cannot_be_out_for_delivery(client):
    item = make_item(client)
    order = place_order(client, item["id"], order_type="takeout")

    response = client.put(f"/orders/{order['id']}/status",
                          json={"status": "out for delivery"})

    assert response.status_code == 400


# ---------- payments (2.2) ----------

def test_payment_must_match_total_and_cannot_be_repeated(client):
    item = make_item(client, price=10.00)
    order = place_order(client, item["id"], quantity=2)  # total 20.00
    payment = {"order_id": order["id"], "payment_type": "credit card",
               "card_4digits": "4242", "amount": 20.00}

    wrong = client.post("/payments/", json={**payment, "amount": 5.00})
    assert wrong.status_code == 400

    paid = client.post("/payments/", json=payment)
    assert paid.status_code == 200
    assert paid.json()["transaction_status"] == "Completed"

    again = client.post("/payments/", json=payment)
    assert again.status_code == 400
    assert "already" in again.json()["detail"].lower()


# ---------- reviews (2.6) ----------

def test_review_rules(client):
    ordered_item = make_item(client, name="Ordered Dish")
    other_item = make_item(client, name="Other Dish")
    order = place_order(client, ordered_item["id"])
    review = {"order_id": order["id"], "review_item_id": ordered_item["id"],
              "score": 5, "review_text": "Great"}

    good = client.post("/reviews/", json=review)
    assert good.status_code == 200
    assert good.json()["customer_name"] == "Test Guest"

    duplicate = client.post("/reviews/", json=review)
    assert duplicate.status_code == 400

    not_ordered = client.post("/reviews/", json={
        **review, "review_item_id": other_item["id"]})
    assert not_ordered.status_code == 400

    bad_score = client.post("/reviews/", json={**review, "score": 6})
    assert bad_score.status_code == 422