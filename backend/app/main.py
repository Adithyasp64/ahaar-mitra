from fastapi import FastAPI
from app.database import engine
from app.database import engine, Base
from app import models

app = FastAPI(title="AhaarMitra API")

@app.get("/")
def home():
    return {
        "message": "Welcome to AhaarMitra API!",
        "status": "running"
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/db-check")
def database_check():
    try:
        with engine.connect() as connection:
            return {"database": "Connected successfully!"}
    except Exception as e:
        return {"error": str(e)}

Base.metadata.create_all(bind=engine)