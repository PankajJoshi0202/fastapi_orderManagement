# from fastapi import APIRouter, Depends, HTTPException
# from sqlalchemy.orm import Session

# from database import get_db
# from model.model import UserModel
# from users.auth import verify_password
# from schema.UsersPydantic import UserLogin
# from users.jwt_handler import create_access_token

# router = APIRouter()

# @router.post("/userlogin/")
# def login(user: UserLogin,db: Session = Depends(get_db)):

#     person = (db.query(UserModel).filter(UserModel.email == user.email).first())

#     if not person:
#         raise HTTPException(status_code=400,detail="User not found")

#     if not verify_password(user.password,person.password):
#         raise HTTPException(status_code=400,detail="Invalid credentials")

#     access_token = create_access_token(
#         data={
#             "sub": str(person.id),
#             "email": person.email,
#             "role": person.role
#         }
#     )

#     return {
#         "message": "Login successful",
#         "access_token": access_token,
#         "user_id": person.id,
#         "email": person.email,
#         "role": person.role
#     }
from fastapi import HTTPException

from model.model import UserModel
from users.auth import verify_password
from users.jwt_handler import create_access_token


class UserLoginService:

    def __init__(self, db):
        self.db = db

    def user_login(self, user):

        person = (
            self.db.query(UserModel)
            .filter(UserModel.email == user.email)
            .first()
        )

        if not person:
            raise HTTPException(
                status_code=404,
                detail="Person needs to register first"
            )

        if not verify_password(user.password, person.password):
            raise HTTPException(
                status_code=400,
                detail="Invalid credentials"
            )

        access_token = create_access_token(
            data={
                "sub": str(person.id),
                "email": person.email,
                "role": person.role
            }
        )

        return {
            "message": "Login successful",
            "access_token": access_token,
            "user_id": person.id,
            "email": person.email,
            "role": person.role
        }