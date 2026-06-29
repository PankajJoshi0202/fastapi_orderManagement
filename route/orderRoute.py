from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from schema.orderpydantic import (OrderCreate,OrderResponse,OrderStatus)
from service.order import OrderService

route = APIRouter(prefix="/order",tags=["Order"])


@route.post("/orders/", response_model=OrderResponse)
def create_order(order: OrderCreate,db: Session = Depends(get_db)):
    service = OrderService(db)
    return service.create_order(order)


@route.patch("/status/{id}")
def update_order_status(id: int,data: OrderStatus,db: Session = Depends(get_db)):
    service = OrderService(db)
    return service.update_order_status(id, data)


@route.get("/get_all_order_detail",response_model=list[OrderResponse])
def get_all_orders(db: Session = Depends(get_db)):
    service = OrderService(db)
    return service.get_all_orders()


@route.get("/getOrder/{id}",response_model=OrderResponse)
def get_order(id: int,db: Session = Depends(get_db)):
    service = OrderService(db)
    return service.get_order_by_id(id)