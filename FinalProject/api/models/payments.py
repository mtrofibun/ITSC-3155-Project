
from sqlalchemy import Column, Integer, String, DECIMAL, ForeignKey,DateTime
from datetime import datetime
from sqlalchemy.orm import relationship
from ..dependencies.database import Base


class Payment(Base):
    __tablename__ = "payments"

    payment_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    order_id = Column(Integer, ForeignKey("orders.id"), nullable=False)
    
    payment_type = Column(String(50), nullable=False)
    card_4digits = Column(String(4), nullable=True)
    transaction_id = Column(String(255), nullable=True)
    transaction_status = Column(String(50), nullable=False)
    amount = Column(DECIMAL(10, 2), nullable=False)
    payment_date = Column(DateTime, nullable=False, default=datetime.now)
    order = relationship("Order", back_populates="payments")
