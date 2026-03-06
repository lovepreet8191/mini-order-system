from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.services import user_service

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/users")
def create_user(name: str, email: str, db: Session = Depends(get_db)):
    return user_service.create_user(db, name, email)

@router.get("/users")
def get_users(db: Session = Depends(get_db)):
    return user_service.get_users(db)