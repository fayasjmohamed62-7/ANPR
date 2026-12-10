from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.sql import func
from app.database import Base


class VehicleEvent(Base):
    __tablename__ = "vehicle_events"

    id = Column(Integer, primary_key=True, index=True)
    plate_number = Column(String(20), nullable=False)
    confidence = Column(Float, nullable=False)
    event_type = Column(String(20), nullable=False)
    created_at = Column(DateTime, server_default=func.now())