
import uuid
from datetime import datetime
from sqlalchemy import (
    Column, Integer, String, DECIMAL,
    DateTime, ForeignKey
)
from sqlalchemy.orm import relationship
from ..dependencies.database import Base
from .order_promotions import order_promotions


class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)

    customer_id = Column(
        Integer,
        ForeignKey("customers.id"),
        nullable=False
    )

    tracking_number = Column(
        String(36),
        unique=True,
        nullable=False,
        default=lambda: str(uuid.uuid4())
    )

    customer_name = Column(String(100), nullable=False)
    customer_phone = Column(String(20), nullable=False)
    customer_address = Column(String(200), nullable=True)

    order_type = Column(String(20), nullable=False)

    status = Column(String(30), nullable=False, default="Pending")

    order_date = Column(DateTime, nullable=False, default=datetime.now)

    subtotal = Column(DECIMAL(10, 2), nullable=False, default=0)
    discount = Column(DECIMAL(10, 2), nullable=False, default=0)
    total_price = Column(DECIMAL(10, 2), nullable=False, default=0)

    customer = relationship("Customer", back_populates="orders")

    order_details = relationship(
        "OrderDetail",
        back_populates="order",
        cascade="all, delete-orphan"
    )

    promotions = relationship(
        "Promotions",
        secondary=order_promotions,
        back_populates="orders"
    )

    payments = relationship("Payment", back_populates="order")

    reviews = relationship("Review", back_populates="order")

