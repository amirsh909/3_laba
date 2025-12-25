from fastapi import APIRouter, HTTPException, status, Depends
from sqlmodel import Session, select
from database import get_session
from models.booking import Booking, BookingCreate, BookingStatus
from typing import List

router = APIRouter(prefix="/bookings", tags=["Bookings"])


@router.post("/", status_code=status.HTTP_201_CREATED)
def create_booking(data: BookingCreate, session: Session = Depends(get_session)):
    if data.start_date >= data.end_date:
        raise HTTPException(status_code=400, detail="Invalid date range")

    statement = select(Booking).where(
        Booking.room_id == data.room_id,
        Booking.status == BookingStatus.active,
        data.start_date < Booking.end_date,
        data.end_date > Booking.start_date
    )

    conflict = session.exec(statement).first()
    if conflict:
        raise HTTPException(status_code=409, detail="Room already booked")

    booking = Booking(**data.dict())
    session.add(booking)
    session.commit()

    return {"message": "Booking created successfully"}


@router.get("/", response_model=List[Booking])
def get_all_bookings(session: Session = Depends(get_session)):
    return session.exec(select(Booking)).all()


@router.get("/user/{user_id}", response_model=List[Booking])
def get_user_bookings(user_id: int, session: Session = Depends(get_session)):
    bookings = session.exec(select(Booking).where(Booking.user_id == user_id)).all()
    if not bookings:
        raise HTTPException(status_code=404, detail="No bookings found")
    return bookings


@router.put("/{booking_id}/cancel")
def cancel_booking(booking_id: int, session: Session = Depends(get_session)):
    booking = session.get(Booking, booking_id)
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")

    booking.status = BookingStatus.cancelled
    session.add(booking)
    session.commit()

    return {"message": "Booking cancelled successfully"}
