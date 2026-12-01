from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..controllers import reviews as controller
from ..schemas import reviews as schema
from ..dependencies.database import get_db

router = APIRouter(
    tags=['Reviews'],
    prefix="/reviews"
)


@router.post("/", response_model=schema.Review)
def create(request: schema.ReviewCreate, db: Session = Depends(get_db)):
    return controller.create(db=db, request=request)


@router.get("/", response_model=list[schema.Review])
def read_all(db: Session = Depends(get_db)):
    return controller.read_all(db)


@router.get("/{item_id}", response_model=schema.Review)
def read_one(item_id: int, db: Session = Depends(get_db)):
    return controller.read_one(db, item_id=item_id)


@router.put("/{item_id}", response_model=schema.Review)
def update(item_id: int, request: schema.ReviewUpdate, db: Session = Depends(get_db)):
    return controller.update(db=db, request=request, item_id=item_id)


@router.delete("/{item_id}")
def delete(item_id: int, db: Session = Depends(get_db)):
    return controller.delete(db=db, item_id=item_id)


@router.get("/dish/{dish_id}")
def read_by_dish(dish_id: int, db: Session = Depends(get_db)):
    return controller.read_by_dish(db=db, dish_id=dish_id)


@router.get("/lowest/")
def read_lowest_reviews(db: Session = Depends(get_db)):
    return controller.read_lowest_reviews(db=db)


@router.get("/complaints/")
def read_complaints(db: Session = Depends(get_db)):
    return controller.read_complaints(db=db)


@router.get("/popular-dishes/")
def read_popular_dishes(db: Session = Depends(get_db)):
    return controller.read_popular_dishes(db=db)