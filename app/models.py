from sqlalchemy import Column, Integer, String, Float, Enum, DateTime
from sqlalchemy.sql import func
from enum import Enum as PyEnum
from .database import Base

class TripStatus(PyEnum):
    REQUESTED = "REQUESTED"
    ACCEPTED = "ACCEPTED"
    ONGOING = "ONGOING"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"

class Trip(Base):
    __tablename__ = "trips"

    id = Column(Integer, primary_key=True, index=True)
    rider_id = Column(Integer, index=True, nullable=False)
    driver_id = Column(Integer, nullable=True)
    pickup_location = Column(String, nullable=False)
    dropoff_location = Column(String, nullable=False)
    distance_km = Column(Float, nullable=True)
    status = Column(Enum(TripStatus), default=TripStatus.REQUESTED)
    base_fare = Column(Float, default=5.0)
    surge_multiplier = Column(Float, default=1.0)
    total_fare = Column(Float, nullable=True)
    requested_at = Column(DateTime(timezone=True), server_default=func.now())
