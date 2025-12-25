from sqlmodel import SQLModel, Field
from enum import Enum
from datetime import date
from typing import Optional


class BookingStatus(str, Enum):
    active = "ACTIVE"
    cancelled = "CANCELLED"


class Booking(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int
    room_id: int
    start_date: date
    end_date: date
    status: BookingStatus = BookingStatus.active

    class Config:
        json_schema_extra = {
            "example": {
                "id": 1,
                "user_id": 1,
                "room_id": 2,
                "start_date": "2025-05-10",
                "end_date": "2025-05-15",
                "status": "ACTIVE"
            }
        }


class BookingCreate(SQLModel):
    user_id: int
    room_id: int
    start_date: date
    end_date: date

    class Config:
        json_schema_extra = {
            "example": {
                "user_id": 1,
                "room_id": 2,
                "start_date": "2025-05-10",
                "end_date": "2025-05-15"
            }
        }



