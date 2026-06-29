from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.sql import func
from enum import Enum
from database import Base




class OrderModel(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer,ForeignKey("users.id"),nullable=False)
    shipping_address = Column(String(255), nullable=False)
    total_amount = Column(Integer, nullable=False)
    status = Column(String(50), default="CREATED")
    created_at = Column(DateTime, server_default=func.now() )
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now() )



