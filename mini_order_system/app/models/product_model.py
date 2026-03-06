from sqlalchemy import Column, String, Float, Integer
from app.database import Base

class Product(Base):
    __tablename__ = "products"

    id = Column(String(36), primary_key=True, index=True)
    name = Column(String(100))
    price = Column(Float)
    stock_quantity = Column(Integer)