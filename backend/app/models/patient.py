from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from app.db.base import Base
from datetime import datetime

class PatientRecord(Base):
    __tablename__ = "patient_records"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    patient_name = Column(String)
    age = Column(Integer)
    gender = Column(String)
    medical_history = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
