from typing import Optional
from pydantic import BaseModel,Field
from .menu_items import MenuItem
from decimal import Decimal


class OrderDetailBase(BaseModel):
    menu_item_id: int
    quantity: int = Field(gt=0)


class OrderDetailCreate(OrderDetailBase):
    pass


class OrderDetailUpdate(BaseModel):
    quantity: int = Field(gt=0)


class OrderDetail(OrderDetailBase):
    id: int
    order_id: int
    unit_price: Decimal


    class ConfigDict:
        from_attributes = True

class OrderDetailAdd(OrderDetailCreate):
    order_id: int