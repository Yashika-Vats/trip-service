from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import models, schemas, database
from ..services import is_rider_valid, get_available_driver
from ..models import TripStatus
from datetime import datetime


router = APIRouter(
    prefix="/trips",
    tags=["Trips"]
)

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=schemas.TripResponse)
def create_trip(trip: schemas.TripCreate, db: Session = Depends(get_db)):
    #  Validate rider via Rider Service
    if not is_rider_valid(trip.rider_id):
        raise HTTPException(status_code=400, detail="Invalid rider_id")

    #  Check available drivers via Driver Service
    driver = get_available_driver()
    if not driver:
        raise HTTPException(status_code=400, detail="No active drivers available")

    #  Create Trip with assigned driver
    db_trip = models.Trip(
        rider_id=trip.rider_id,
        driver_id=driver.get("id"),
        pickup_location=trip.pickup_location,
        dropoff_location=trip.dropoff_location,
        status=TripStatus.REQUESTED
    )
    db.add(db_trip)
    db.commit()
    db.refresh(db_trip)

    return db_trip


@router.get("/{trip_id}", response_model=schemas.TripResponse)
def get_trip(trip_id: int, db: Session = Depends(get_db)):
    trip = db.query(models.Trip).filter(models.Trip.id == trip_id).first()
    if not trip:
        raise HTTPException(status_code=404, detail="Trip not found")
    return trip

@router.put("/{trip_id}", response_model=schemas.TripResponse)
def update_trip(trip_id: int, trip_update: schemas.TripUpdate, db: Session = Depends(get_db)):
    trip = db.query(models.Trip).filter(models.Trip.id == trip_id).first()
    if not trip:
        raise HTTPException(status_code=404, detail="Trip not found")

    for key, value in trip_update.dict(exclude_unset=True).items():
        setattr(trip, key, value)

    db.commit()
    db.refresh(trip)
    return trip
