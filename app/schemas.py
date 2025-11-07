from pydantic import BaseModel
from typing import Optional
from enum import Enum

class TripStatus(str, Enum):
    REQUESTED = "REQUESTED"
    ACCEPTED = "ACCEPTED"
    ONGOING = "ONGOING"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"

class TripCreate(BaseModel):
    rider_id: int
    pickup_location: str
    dropoff_location: str

class TripUpdate(BaseModel):
    driver_id: Optional[int] = None
    status: Optional[TripStatus] = None
    total_fare: Optional[float] = None

class TripResponse(BaseModel):
    id: int
    rider_id: int
    driver_id: Optional[int]
    pickup_location: str
    dropoff_location: str
    status: TripStatus
    total_fare: Optional[float]

    class Config:
        orm_mode = True
