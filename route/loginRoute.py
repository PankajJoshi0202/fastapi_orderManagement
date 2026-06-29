from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from schema.UsersPydantic import UserLogin
from service.userlogin import UserLoginService

route = APIRouter(prefix="/auth",tags=["Authentication"])


@route.post("/login")
def login(
    user: UserLogin,
    db: Session = Depends(get_db)
):
    service = UserLoginService(db)
    return service.login(user)