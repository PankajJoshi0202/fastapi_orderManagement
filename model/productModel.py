
from sqlalchemy import Column,Integer,DateTime,String
from database import Base
from sqlalchemy.sql import func

class Products(Base):
    __tablename__="products"
    id=Column(Integer,primary_key=True,index=True)
    name=Column(String(100), nullable=False)
    description=Column(String(250), nullable=False)
    price=Column(Integer, nullable=False)
    stock_quantity=Column(Integer, nullable=False)
    created_at=Column(  DateTime,  server_default=func.now() )
    updated_at=Column(  DateTime, server_default=func.now(), onupdate=func.now())

