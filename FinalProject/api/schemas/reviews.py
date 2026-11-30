from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class ReviewBase(BaseModel):
    review_item_id: int
    customer_name: str
    score: int
    review_text: str



class ReviewCreate(ReviewBase):
    customer_id: int
    order_id: int


class ReviewUpdate(BaseModel):
    customer_name: Optional[str] = None
    score: Optional[int] = None
    review_text: Optional[str] = None


class Review(ReviewBase):
    review_id: int
    customer_id: int
    order_id: int
    review_date: datetime

    class ConfigDict:
            from_attributes = True