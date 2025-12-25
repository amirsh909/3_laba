from fastapi import FastAPI
from sqlmodel import SQLModel
from database import engine
from routes import users, rooms, booking
import uvicorn

app = FastAPI(title="Hotel Microservices API")

app.include_router(users.router)
app.include_router(rooms.router)
app.include_router(booking.router)


@app.on_event("startup")
def on_startup():
    SQLModel.metadata.create_all(engine)


if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)
