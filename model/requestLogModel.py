from database import Base
from sqlalchemy import Column,Integer,String,DateTime
from sqlalchemy.sql import func



class RequestLog(Base):
    __tablename__="RequestLog"
    id=Column(Integer,primary_key=True,index=True)
    method=Column(String(200),nullable=False)
    endpoint=Column(String(200),nullable=False)
    status_code=Column(Integer)
    status_message=Column(String(200))
    create_at=Column(DateTime,server_default=func.now())
    update_at=Column(DateTime,server_default=func.now(),onupdate=func.now())