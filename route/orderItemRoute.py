from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from schema.orderItemsPydantic import (
    OrderItemCreate,
    OrderItemResponse
)
from service.orderItem import OrderItemService

route = APIRouter(prefix="/orderitems",tags=["Order Items"])

@route.post("/",response_model=OrderItemResponse)
def create_order_item(item: OrderItemCreate,db: Session = Depends(get_db)):
    service = OrderItemService(db)
    return service.create_order_item(item)

@route.get("/",response_model=list[OrderItemResponse])
def get_all_order_items(db: Session = Depends(get_db)):
    service = OrderItemService(db)
    return service.get_all_order_items()

@route.get("/{id}",response_model=OrderItemResponse)
def get_order_item_by_id(id: int,db: Session = Depends(get_db)):
    service = OrderItemService(db)
    return service.get_order_item_by_id(id)

@route.delete("/{id}",response_model=OrderItemResponse)
def delete_order_item(id: int,db: Session = Depends(get_db)):
    service = OrderItemService(db)
    return service.delete_order_item(id)