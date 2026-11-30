
from sqlalchemy import Column, Integer, String, DECIMAL, DateTime
from sqlalchemy.orm import relationship
from ..dependencies.database import Base
from .order_promotions import order_promotions


class Promotions(Base):
    __tablename__ = "promotions"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    code = Column(String(100), unique=True, nullable=False)

    discount_percent = Column(
        DECIMAL(5, 2),
        nullable=False,
        default=0
    )

    expiration_date = Column(DateTime, nullable=False)

    orders = relationship(
        "Order",
        secondary=order_promotions,
        back_populates="promotions"
    )
