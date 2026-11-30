from typing import Optional
from decimal import Decimal
from pydantic import BaseModel


class PaymentBase(BaseModel):
    payment_type: str
    card_4digits: str
    amount: Decimal


class PaymentCreate(PaymentBase):
    order_id: int


class PaymentUpdate(BaseModel):
    transaction_status: Optional[str] = None
    transaction_id: Optional[str] = None


class Payment(PaymentBase):
    payment_id: int
    order_id: int
    transaction_status: str
    transaction_id: Optional[str] = None

    class ConfigDict:
            from_attributes = True