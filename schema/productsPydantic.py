from pydantic import BaseModel
from datetime import datetime


class CreateProduct(BaseModel):
    name: str
    description: str
    price: int
    stock_quantity: int


class ResponseProduct(CreateProduct):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True