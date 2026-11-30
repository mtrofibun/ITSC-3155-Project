from datetime import datetime
from decimal import Decimal
from typing import Optional
from pydantic import BaseModel, Field
from .order_details import OrderDetail, OrderDetailCreate


class OrderBase(BaseModel):
    customer_name: str
    customer_phone: str
    customer_address: Optional[str] = None
    order_type: str

class OrderTracking(BaseModel):
    tracking_number: str
    status: str
    order_type: str
    order_date: Optional[datetime] = None
    total_price: Decimal

    class ConfigDict:
        from_attributes = True


class OrderCreate(OrderBase):
    items: list[OrderDetailCreate]
    promo_code: Optional[str] = None


class OrderUpdate(BaseModel):
    customer_name: Optional[str] = None
    customer_phone: Optional[str] = None
    customer_address: Optional[str] = None
    order_type: Optional[str] = None
    status: Optional[str] = None


class OrderStatusUpdate(BaseModel):
    status: str


class Order(OrderBase):
    id: int
    customer_id: int
    tracking_number: str
    status: str
    order_date: Optional[datetime] = None
    subtotal: Decimal
    discount: Decimal
    total_price: Decimal
    order_details: list[OrderDetail] = Field(default_factory=list)

    class ConfigDict:
        from_attributes = True