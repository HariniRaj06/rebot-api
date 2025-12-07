import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from fastapi import FastAPI
from database import Base, engine
from routers import robots, logs

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Robot Management API")

app.include_router(robots.router)
app.include_router(logs.router)

@app.get("/")
def home():
    return {"message": "Robot API is running!"}
