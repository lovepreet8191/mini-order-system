from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.services import product_service

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/products")
def create_product(name: str, price: float, stock_quantity: int, db: Session = Depends(get_db)):
    return product_service.create_product(db, name, price, stock_quantity)

@router.get("/products")
def get_products(db: Session = Depends(get_db)):
    return product_service.get_products(db)