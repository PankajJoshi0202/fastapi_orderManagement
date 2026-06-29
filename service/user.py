
from fastapi import HTTPException

from model.model import UserModel
from users.auth import get_password_hash


class UserService:

    def __init__(self, db):
        self.db = db

    def create_user(self, user):
        existing_user = (self.db.query(UserModel).filter(UserModel.email == user.email).first())
        if existing_user:
            raise HTTPException(status_code=400,detail="Email already registered")

        new_user = UserModel(
            name=user.name,
            email=user.email,
            password=get_password_hash(user.password),
            role=user.role.value
        )

        self.db.add(new_user)
        self.db.commit()
        self.db.refresh(new_user)

        return new_user