from sqlmodel import SQLModel, Field
from enum import Enum
from typing import Optional


class UserRole(str, Enum):
    guest = "guest"
    admin = "admin"


class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    first_name: str
    last_name: str
    phone: str
    email: str = Field(index=True, unique=True)
    password: str
    role: UserRole

    class Config:
        json_schema_extra = {
            "example": {
                "id": 1,
                "first_name": "Ivan",
                "last_name": "Ivanov",
                "phone": "+79998887766",
                "email": "ivan@example.com",
                "role": "guest"
            }
        }


class UserRegister(SQLModel):
    first_name: str
    last_name: str
    phone: str
    email: str
    password: str
    role: UserRole = UserRole.guest

    class Config:
        json_schema_extra = {
            "example": {
                "first_name": "Ivan",
                "last_name": "Ivanov",
                "phone": "+79998887766",
                "email": "ivan@example.com",
                "password": "strong_password",
                "role": "guest"
            }
        }


class UserLogin(SQLModel):
    email: str
    password: str

    class Config:
        json_schema_extra = {
            "example": {
                "email": "ivan@example.com",
                "password": "strong_password"
            }
        }



