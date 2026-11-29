from sqlalchemy import Table, Column, Integer, ForeignKey
from ..dependencies.database import Base

order_promotions = Table(
    "order_promotions",
    Base.metadata,
    Column("order_id", Integer, ForeignKey("orders.id"), primary_key=True),
    Column("promotion_id", Integer, ForeignKey("promotions.id"), primary_key=True)
)