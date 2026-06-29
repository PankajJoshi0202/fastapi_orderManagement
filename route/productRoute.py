from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from database import get_db
from schema.productsPydantic import (
    CreateProduct,
    ResponseProduct
)
from service.product import ProductService
from users.dependencies import get_current_user
from users.role_checker import admin_only

route = APIRouter(prefix="/products",tags=["Products"])

@route.post("/",response_model=ResponseProduct)
def add_product(product: CreateProduct,db: Session = Depends(get_db),current_user=Depends(admin_only)):
    service = ProductService(db)
    return service.add_product(product)

@route.get("/",response_model=list[ResponseProduct])
def get_all_products(db: Session = Depends(get_db),current_user=Depends(get_current_user),
                     offset: int = Query(default=0, ge=0),
                     limit: int = Query(default=10, ge=1, le=100)):
    service = ProductService(db)
    return service.get_all_products(offset, limit)

@route.get("/{id}",response_model=ResponseProduct)
def get_product_by_id(id: int,db: Session = Depends(get_db),current_user=Depends(get_current_user)):
    service = ProductService(db)
    return service.get_product_by_id(id)

@route.put("/{id}",response_model=ResponseProduct)
def update_product(id: int,product_data: CreateProduct,db: Session = Depends(get_db),current_user=Depends(admin_only)):
    service = ProductService(db)
    return service.update_product(id, product_data)

@route.delete("/{id}",response_model=ResponseProduct)
def delete_product(id: int,db: Session = Depends(get_db),current_user=Depends(admin_only)):
    service = ProductService(db)
    return service.delete_product(id)