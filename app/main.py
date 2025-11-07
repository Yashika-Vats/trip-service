from fastapi import FastAPI
from .routes import trips
from .database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Trip Service", version="1.0")

app.include_router(trips.router)

@app.get("/health")
def health_check():
    return {"status": "Trip Service is healthy 🚖"}
