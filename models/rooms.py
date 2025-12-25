from sqlmodel import SQLModel, Field
from typing import Optional


class Room(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    room_number: int
    floor: int
    price_per_night: float
    area: float
    description: Optional[str] = None

    class Config:
        json_schema_extra = {
            "example": {
                "id": 1,
                "room_number": 101,
                "floor": 1,
                "price_per_night": 4500.0,
                "area": 28.5,
                "description": "Comfortable room with a double bed"
            }
        }


class RoomCreate(SQLModel):
    room_number: int
    floor: int
    price_per_night: float
    area: float
    description: Optional[str] = None

    class Config:
        json_schema_extra = {
            "example": {
                "room_number": 101,
                "floor": 1,
                "price_per_night": 4500.0,
                "area": 28.5,
                "description": "Comfortable room with a double bed"
            }
        }


class RoomUpdate(SQLModel):
    price_per_night: Optional[float] = None
    area: Optional[float] = None
    description: Optional[str] = None

