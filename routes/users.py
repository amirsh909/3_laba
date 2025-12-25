from fastapi import APIRouter, HTTPException, status, Depends
from sqlmodel import Session, select
from models.users import User, UserRegister, UserLogin
from database import get_session
from typing import List

router = APIRouter(prefix="/users", tags=["Users"])


@router.post("/register", status_code=status.HTTP_201_CREATED)
def register_user(data: UserRegister, session: Session = Depends(get_session)):
    statement = select(User).where(
        (User.email == data.email) | (User.phone == data.phone)
    )
    existing_user = session.exec(statement).first()

    if existing_user:
        if existing_user.email == data.email:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="User with this email already exists"
            )
        if existing_user.phone == data.phone:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="User with this phone number already exists"
            )

    user = User(**data.dict())
    session.add(user)
    session.commit()
    session.refresh(user)

    return {"message": "User signed up successfully"}


@router.post("/login")
def login_user(data: UserLogin, session: Session = Depends(get_session)):
    statement = select(User).where(
        User.email == data.email,
        User.password == data.password
    )
    user = session.exec(statement).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    return {"message": "User signed in successfully"}


@router.get("/", response_model=List[User])
def get_all_users(session: Session = Depends(get_session)):
    return session.exec(select(User)).all()


@router.get("/{email}", response_model=User)
def get_user_by_email(email: str, session: Session = Depends(get_session)):
    user = session.exec(select(User).where(User.email == email)).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return user


@router.put("/{email}/password")
def change_password(email: str, new_password: str, session: Session = Depends(get_session)):
    user = session.exec(select(User).where(User.email == email)).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    user.password = new_password
    session.add(user)
    session.commit()

    return {"message": "Password updated successfully"}


@router.delete("/{email}")
def delete_user(email: str, session: Session = Depends(get_session)):
    user = session.exec(select(User).where(User.email == email)).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    session.delete(user)
    session.commit()

    return {"message": "User deleted successfully"}
