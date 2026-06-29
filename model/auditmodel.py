
from sqlalchemy import Column,Integer,String,DateTime,ForeignKey
from sqlalchemy.sql import func
from database import Base
from model.orderModel import OrderModel


class Audit():
    __tablename__="audit"
    id=Column(Integer,primary_key=True,index=True)
    entity_id=Column(Integer,ForeignKey(OrderModel.id),nullable=False)
    new_data=Column(String(200))
    old_data=Column(String(200))
    create_at=Column(DateTime,server_default=func.now())
    update_at=Column(DateTime,server_default=func.now(),onupdate=func.now())
