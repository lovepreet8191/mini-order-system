from sqlalchemy import Column, String, Float, DateTime, ForeignKey
from sqlalchemy.sql import func
from app.database import Base

class Order(Base):
    __tablename__ = "orders"

    id = Column(String(36), primary_key=True, index=True)
    user_id = Column(String(36), ForeignKey("users.id"))
    total_amount = Column(Float)
    status = Column(String(20), default="created")
    created_at = Column(DateTime(timezone=True), server_default=func.now())