from sqlalchemy import Column, Integer, ForeignKey,DateTime
from sqlalchemy.sql import func
from database import Base


class OrderItemModel(Base):
    __tablename__ = "order_items"

    id = Column(Integer, primary_key=True)
    order_id = Column(Integer,ForeignKey("orders.id") )
    product_id = Column(Integer,ForeignKey("products.id"))
    quantity = Column(Integer)
    unit_price = Column(Integer)
    created_at = Column(DateTime, server_default=func.now() )
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now() )