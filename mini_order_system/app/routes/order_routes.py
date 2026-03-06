from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.services import order_service

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/orders")
def create_order(user_id: str, product_id: str, quantity: int, db: Session = Depends(get_db)):
    return order_service.create_order(db, user_id, product_id, quantity)

@router.get("/orders")
def get_orders(db: Session = Depends(get_db)):
    return order_service.get_orders(db)

@router.put("/orders/{order_id}/cancel")
def cancel_order(order_id: str, db: Session = Depends(get_db)):
    return order_service.cancel_order(db, order_id)