from fastapi import APIRouter, HTTPException, status, Depends
from sqlmodel import Session, select
from database import get_session
from models.rooms import Room, RoomCreate, RoomUpdate, Room
from typing import List

router = APIRouter(prefix="/rooms", tags=["Rooms"])


@router.post("/", status_code=status.HTTP_201_CREATED)
def create_room(data: RoomCreate, session: Session = Depends(get_session)):
    room = Room(**data.dict())
    session.add(room)
    session.commit()
    return {"message": "Room created successfully"}


@router.get("/", response_model=List[Room])
def get_all_rooms(session: Session = Depends(get_session)):
    return session.exec(select(Room)).all()


@router.get("/{room_id}", response_model=Room)
def get_room(room_id: int, session: Session = Depends(get_session)):
    room = session.get(Room, room_id)
    if not room:
        raise HTTPException(status_code=404, detail="Room not found")
    return room


@router.put("/{room_id}")
def update_room(room_id: int, data: RoomUpdate, session: Session = Depends(get_session)):
    room = session.get(Room, room_id)
    if not room:
        raise HTTPException(status_code=404, detail="Room not found")

    for key, value in data.dict(exclude_unset=True).items():
        setattr(room, key, value)

    session.add(room)
    session.commit()
    return {"message": "Room updated successfully"}


@router.delete("/{room_id}")
def delete_room(room_id: int, session: Session = Depends(get_session)):
    room = session.get(Room, room_id)
    if not room:
        raise HTTPException(status_code=404, detail="Room not found")

    session.delete(room)
    session.commit()
    return {"message": "Room deleted successfully"}
