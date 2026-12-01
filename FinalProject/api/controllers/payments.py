import uuid
from decimal import Decimal
from sqlalchemy.orm import Session
from fastapi import HTTPException, status, Response
from ..models import payments as model
from ..models import orders as order_model
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import func
from datetime import date

PAYMENT_TYPES = ("credit card", "debit card")


def create(db: Session, request):
    payment_type = request.payment_type.strip().lower()
    if payment_type not in PAYMENT_TYPES:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                            detail="payment_type must be 'credit card' or 'debit card'")
    digits = (request.card_4digits or "").strip()
    if not (digits.isdigit() and len(digits) == 4):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                            detail="card_4digits must be exactly 4 digits")

    order = db.query(order_model.Order).filter(
        order_model.Order.id == request.order_id).first()
    if not order:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order not found")
    if order.status.lower() == "cancelled":
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                            detail="Cannot pay for a cancelled order")
    if Decimal(request.amount) != Decimal(order.total_price):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                            detail=f"Amount must match the order total of {order.total_price}")

    already_paid = db.query(model.Payment).filter(
        model.Payment.order_id == request.order_id,
        model.Payment.transaction_status == "Completed").first()
    if already_paid:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                            detail="This order has already been paid")

    new_item = model.Payment(
        order_id=request.order_id,
        payment_type=payment_type,
        card_4digits=digits,
        transaction_id=str(uuid.uuid4()),
        transaction_status="Completed",
        amount=request.amount
    )
    try:
        db.add(new_item)
        if order.status.lower() == "pending":
            order.status = "Confirmed"
        db.commit()
        db.refresh(new_item)
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    return new_item

def read_all(db: Session):
    try:
        result = db.query(model.Payment).all()
    except SQLAlchemyError as e:
        error = str(e.__dict__['orig'])
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=error)
    return result


def read_one(db: Session, item_id):
    try:
        item = db.query(model.Payment).filter(model.Payment.payment_id == item_id).first()
        if not item:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Id not found!")
    except SQLAlchemyError as e:
        error = str(e.__dict__['orig'])
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=error)
    return item


def update(db: Session, item_id, request):
    try:
        item = db.query(model.Payment).filter(model.Payment.payment_id == item_id)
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
        item = db.query(model.Payment).filter(model.Payment.payment_id == item_id)
        if not item.first():
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Id not found!")
        item.delete(synchronize_session=False)
        db.commit()
    except SQLAlchemyError as e:
        error = str(e.__dict__['orig'])
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=error)
    return Response(status_code=status.HTTP_204_NO_CONTENT)


def read_daily_revenue(db: Session, selected_date: date):
    revenue = db.query(
        func.sum(model.Payment.amount)
    ).filter(
        func.date(model.Payment.payment_date) == selected_date,
        model.Payment.transaction_status == "Completed"
    ).scalar()

    return revenue or Decimal("0.00")
