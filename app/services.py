# app/services.py
import os
import requests

# URLs for Rider and Driver services
RIDER_SERVICE_URL = os.getenv("RIDER_SERVICE_URL", "http://localhost:8003")
DRIVER_SERVICE_URL = os.getenv("DRIVER_SERVICE_URL", "http://localhost:8001")

# Validate if a rider exists
def is_rider_valid(rider_id: int) -> bool:
    try:
        response = requests.get(f"{RIDER_SERVICE_URL}/v1/riders/{rider_id}")
        return response.status_code == 200
    except requests.RequestException:
        return False

# Get an available driver (simple pick first)
def get_available_driver() -> dict:
    try:
        response = requests.get(f"{DRIVER_SERVICE_URL}/v1/drivers?is_active=true")
        if response.status_code == 200:
            drivers = response.json()
            if drivers:
                return drivers[0]  # Pick the first available driver
        return None
    except requests.RequestException:
        return None
