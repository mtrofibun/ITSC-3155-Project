from sqlalchemy.orm import Session
from fastapi import HTTPException, status, Response
from ..models import reviews as model
from ..models import orders as order_model
from ..models import order_details as detail_model
from ..models import menu_items as menu_model
from sqlalchemy.exc import SQLAlchemyError
from ..models import menu_items as menu_model
from ..models import order_details as order_detail_model
from sqlalchemy import func

def create(db: Session, request):
    order = db.query(order_model.Order).filter(
        order_model.Order.id == request.order_id).first()
    if not order:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order not found")

    ordered = db.query(detail_model.OrderDetail).filter(
        detail_model.OrderDetail.order_id == request.order_id,
        detail_model.OrderDetail.menu_item_id == request.review_item_id).first()
    if not ordered:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                            detail="That dish was not part of this order")

    existing = db.query(model.Review).filter(
        model.Review.order_id == request.order_id,
        model.Review.review_item_id == request.review_item_id).first()
    if existing:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                            detail="You already reviewed this dish for this order")

    new_item = model.Review(
        customer_id=order.customer_id,
        customer_name=order.customer_name,
        order_id=order.id,
        review_item_id=request.review_item_id,
        score=request.score,
        review_text=request.review_text
    )
    try:
        db.add(new_item)
        db.commit()
        db.refresh(new_item)
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    return new_item

def read_all(db: Session):
    try:
        result = db.query(model.Review).all()
    except SQLAlchemyError as e:
        error = str(e.__dict__['orig'])
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=error)
    return result


def read_one(db: Session, item_id):
    try:
        item = db.query(model.Review).filter(model.Review.review_id == item_id).first()
        if not item:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Id not found!")
    except SQLAlchemyError as e:
        error = str(e.__dict__['orig'])
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=error)
    return item


def update(db: Session, item_id, request):
    try:
        item = db.query(model.Review).filter(model.Review.review_id == item_id)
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
        item = db.query(model.Review).filter(model.Review.review_id == item_id)
        if not item.first():
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Id not found!")
        item.delete(synchronize_session=False)
        db.commit()
    except SQLAlchemyError as e:
        error = str(e.__dict__['orig'])
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=error)
    return Response(status_code=status.HTTP_204_NO_CONTENT)

def read_by_dish(db: Session, dish_id: int):
    try:
        reviews = db.query(model.Review).filter(
            model.Review.review_item_id == dish_id
        ).all()

        if not reviews:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="No reviews found for this dish"
            )

    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e.__dict__['orig'])
        )

    return reviews

def read_lowest_reviews(db: Session):
    try:
        lowest_score = db.query(
            model.Review.score
        ).order_by(
            model.Review.score.asc()
        ).first()

        if not lowest_score:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="No reviews found"
            )

        reviews = db.query(model.Review).filter(
            model.Review.score == lowest_score[0]
        ).all()

    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e.__dict__['orig'])
        )

    return reviews

def read_complaints(db: Session):
    try:
        complaints = db.query(model.Review).filter(
            model.Review.score <= 2
        ).all()

        return complaints

    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e.__dict__['orig'])
        )

def read_popular_dishes(db: Session):
    popular_dishes = db.query(
        menu_model.MenuItem.name,
        func.sum(order_detail_model.OrderDetail.quantity).label("total_orders")
    ).join(
        order_detail_model.OrderDetail,
        menu_model.MenuItem.id == order_detail_model.OrderDetail.menu_item_id
    ).group_by(
        menu_model.MenuItem.id,
        menu_model.MenuItem.name
    ).order_by(
        func.sum(order_detail_model.OrderDetail.quantity).desc()
    ).all()

    results = []

    for dish in popular_dishes:
        results.append({
            "name": dish.name,
            "total_orders": dish.total_orders
        })

    return results