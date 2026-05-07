
from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from app.db.base import Base
from datetime import datetime

class Prediction(Base):
    __tablename__ = "predictions"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    disease = Column(String)
    result = Column(Integer)
    probability = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)
