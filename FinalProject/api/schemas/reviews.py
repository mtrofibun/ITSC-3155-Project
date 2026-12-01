from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class ReviewBase(BaseModel):
    review_item_id: int
    score: int = Field(ge=1, le=5)
    review_text: str


class ReviewCreate(ReviewBase):
    order_id: int


class ReviewUpdate(BaseModel):
    score: Optional[int] = Field(default=None, ge=1, le=5)
    review_text: Optional[str] = None


class Review(ReviewBase):
    review_id: int
    customer_id: int
    customer_name: str
    order_id: int
    review_date: datetime

    class ConfigDict:
        from_attributes = True