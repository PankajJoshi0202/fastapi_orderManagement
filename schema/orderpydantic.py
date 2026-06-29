from pydantic import BaseModel
from datetime import datetime
from enum import Enum


class OrderStatus(str, Enum):
    CREATED = "CREATED"
    PROCESSED = "PROCESSED"
    SHIPPED = "SHIPPED"
    DELIVERED = "DELIVERED"


class OrderCreate(BaseModel):
    customer_id: int
    shipping_address: str
    total_amount: int

class orderStatus(BaseModel):
    status:OrderCreate    


class OrderResponse(BaseModel):
    id: int
    customer_id: int
    shipping_address: str
    total_amount: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True