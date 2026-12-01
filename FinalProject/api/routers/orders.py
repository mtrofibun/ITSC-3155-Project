from fastapi import APIRouter, Depends, FastAPI, status, Response
from datetime import date
from sqlalchemy.orm import Session
from ..controllers import orders as controller
from ..schemas import orders as schema
from ..dependencies.database import engine, get_db
from ..controllers import orders as controller
from ..schemas import orders as schema

router = APIRouter(
    tags=['Orders'],
    prefix="/orders"
)


@router.post("/", response_model=schema.Order)
def create(request: schema.OrderCreate, db: Session = Depends(get_db)):
    return controller.create(db=db, request=request)


@router.get("/", response_model=list[schema.Order])
def read_all(db: Session = Depends(get_db)):
    return controller.read_all(db)

@router.get("/track/{tracking_number}", response_model=schema.OrderTracking)
def track(tracking_number: str, db: Session = Depends(get_db)):
    return controller.read_by_tracking(db, tracking_number)


@router.put("/{item_id}/status", response_model=schema.Order)
def update_status(item_id: int, request: schema.OrderStatusUpdate, db: Session = Depends(get_db)):
    return controller.update_status(db=db, item_id=item_id, request=request)

@router.get("/{item_id}", response_model=schema.Order)
def read_one(item_id: int, db: Session = Depends(get_db)):
    return controller.read_one(db, item_id=item_id)


@router.put("/{item_id}", response_model=schema.Order)
def update(item_id: int, request: schema.OrderUpdate, db: Session = Depends(get_db)):
    return controller.update(db=db, request=request, item_id=item_id)


@router.delete("/{item_id}")
def delete(item_id: int, db: Session = Depends(get_db)):
    return controller.delete(db=db, item_id=item_id)

@router.get("/date-range/")
def read_by_date_range(
    start_date: date,
    end_date: date,
    db: Session = Depends(get_db)
):
    return controller.read_by_date_range(
        db=db,
        start_date=start_date,
        end_date=end_date
    )
