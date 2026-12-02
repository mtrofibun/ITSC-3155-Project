from datetime import datetime, date
from decimal import Decimal, ROUND_HALF_UP
from sqlalchemy.orm import Session
from fastapi import HTTPException, status, Response, Depends
from ..models import orders as model
from ..models import order_details as detail_model
from ..models import menu_items as menu_model
from ..models import customers as customer_model
from ..models import promotions as promo_model
from ..models import recipes as recipe_model
from ..models import ingredients as ingredient_model
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import func

ORDER_TYPES = ("takeout", "delivery")


def create(db: Session, request):
    # --- validate everything before writing anything ---
    order_type = request.order_type.strip().lower()
    if order_type not in ORDER_TYPES:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                            detail="order_type must be 'takeout' or 'delivery'")
    if order_type == "delivery" and not (request.customer_address or "").strip():
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                            detail="Delivery orders require an address")
    if not request.items:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                            detail="An order needs at least one item")

    lines = []
    subtotal = Decimal("0")
    for item in request.items:
        menu_item = db.query(menu_model.MenuItem).filter(
            menu_model.MenuItem.id == item.menu_item_id).first()
        if not menu_item:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                                detail=f"Menu item {item.menu_item_id} not found")
        lines.append((menu_item, item.quantity))
        subtotal += menu_item.price * item.quantity

    
    check_stock(db,lines)

    promo = None
    discount = Decimal("0")
    if request.promo_code:
        promo = db.query(promo_model.Promotions).filter(
            promo_model.Promotions.code == request.promo_code).first()
        if not promo:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                                detail="Promo code not found")
        if promo.expiration_date < datetime.now():
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                                detail="Promo code has expired")
        discount = (subtotal * Decimal(promo.discount_percent) / 100).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP)

    # --- write ---
    try:
        customer = db.query(customer_model.Customer).filter(
            customer_model.Customer.phone == request.customer_phone).first()
        if not customer:
            customer = customer_model.Customer(
                name=request.customer_name, phone=request.customer_phone)
            db.add(customer)
            db.flush()

        new_order = model.Order(
            customer_id=customer.id,
            customer_name=request.customer_name,
            customer_phone=request.customer_phone,
            customer_address=request.customer_address,
            order_type=order_type,
            subtotal=subtotal,
            discount=discount,
            total_price=subtotal - discount,
        )
        db.add(new_order)
        db.flush()

        for menu_item, quantity in lines:
            recipes = db.query(recipe_model.Recipe).filter(
                recipe_model.Recipe.menu_item_id == menu_item.id).all()
            for recipe in recipes:
                ingredient = db.query(ingredient_model.Ingredient).filter(
                    ingredient_model.Ingredient.id == recipe.ingredient_id
                ).first()
                ingredient.amount -= recipe.quantity_need * quantity
            db.add(detail_model.OrderDetail(
                order_id=new_order.id,
                menu_item_id=menu_item.id,
                quantity=quantity,
                unit_price=menu_item.price,
            ))

        if promo:
            new_order.promotions.append(promo)
        
        db.commit()
        db.refresh(new_order)
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

    return new_order

def read_all(db: Session):
    try:
        result = db.query(model.Order).all()
    except SQLAlchemyError as e:
        error = str(e.__dict__['orig'])
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=error)
    return result


def read_one(db: Session, item_id):
    try:
        item = db.query(model.Order).filter(model.Order.id == item_id).first()
        if not item:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Id not found!")
    except SQLAlchemyError as e:
        error = str(e.__dict__['orig'])
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=error)
    return item


def update(db: Session, item_id, request):
    try:
        item = db.query(model.Order).filter(model.Order.id == item_id)
        if not item.first():
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Id not found!")
        update_data = request.dict(exclude_unset=True)
        item.update(update_data, synchronize_session=False)
        db.commit()
    except SQLAlchemyError as e:
        error = str(e.__dict__['orig'])
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=error)
    return item.first()


def delete(db: Session, item_id):
    try:
        item = db.query(model.Order).filter(model.Order.id == item_id)
        if not item.first():
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Id not found!")
        item.delete(synchronize_session=False)
        db.commit()
    except SQLAlchemyError as e:
        error = str(e.__dict__['orig'])
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=error)
    return Response(status_code=status.HTTP_204_NO_CONTENT)

STATUSES = ("pending", "confirmed", "preparing", "out for delivery",
            "ready for pickup", "completed", "cancelled")


def read_by_tracking(db: Session, tracking_number: str):
    item = db.query(model.Order).filter(
        model.Order.tracking_number == tracking_number).first()
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="Tracking number not found")
    return item


def update_status(db: Session, item_id: int, request):
    new_status = request.status.strip().lower()
    if new_status not in STATUSES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"status must be one of: {', '.join(STATUSES)}")
    item = db.query(model.Order).filter(model.Order.id == item_id).first()
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="Id not found!")
    if new_status == "out for delivery" and item.order_type != "delivery":
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                            detail="Only delivery orders can be out for delivery")
    if new_status == "ready for pickup" and item.order_type != "takeout":
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                            detail="Only takeout orders can be ready for pickup")
    try:
        item.status = new_status.title()
        db.commit()
        db.refresh(item)
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    return item

def check_stock(db: Session, lines):
    required = {}

    for menu_item, quantity in lines:
        recipes = db.query(recipe_model.Recipe).filter(
            recipe_model.Recipe.menu_item_id == menu_item.id
        ).all()

        for recipe in recipes:
            ingredient_id = recipe.ingredient_id

            required[ingredient_id] = required.get(ingredient_id, 0) + (
                recipe.quantity_need * quantity
            )

    for ingredient_id, needed in required.items():
        ingredient = db.query(ingredient_model.Ingredient).filter(
            ingredient_model.Ingredient.id == ingredient_id
        ).first()

        if ingredient.amount < needed:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Not enough {ingredient.name}. "
                       f"Available: {ingredient.amount}, Needed: {needed}"
            )


def read_by_date_range(db: Session, start_date: date, end_date: date):
    try:
        orders = db.query(model.Order).filter(
            func.date(model.Order.order_date) >= start_date,
            func.date(model.Order.order_date) <= end_date
        ).all()

        return orders

    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e.__dict__['orig'])
        )