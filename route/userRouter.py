from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from database import get_db
from schema.UsersPydantic import (UserCreate,UserLogin,UserResponse)
from service.user import UserService


route=APIRouter(prefix="/users",tags=["Users"])


@route.post("/",response_model=UserResponse)
def create_user(user:UserCreate,db:Session=Depends(get_db)):
    service=UserService(db)
    return service.create_user(user)