from pydantic import BaseModel, EmailStr, field_validator
from datetime import datetime
from enum import Enum
import re


class RoleName(str, Enum):
    ADMIN = "admin"
    CUSTOMER = "customer"
    CUSTOMER_SUPPORT = "customersupport"


PASSWORD_REGEX = r'^(?=.*[A-Z])(?=.*\d)(?=.*[!@#$%^&*()_+\-=\[\]{};\'":\\|,.<>/?]).{8,}$'


class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str
    role: RoleName

    @field_validator("password")
    @classmethod
    def password_validation(cls, v: str) -> str:
        if not re.match(PASSWORD_REGEX, v):
            raise ValueError(
                "Password must be 8+ chars with digits, uppercase, and special chars."
            )
        return v


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    role: RoleName
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True