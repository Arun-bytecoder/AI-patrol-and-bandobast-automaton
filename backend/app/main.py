from fastapi import FastAPI
from app.routers import video, health
from app.db import engine
from app.models.event import Base
from app.routers import alerts
from app.routers import intelligence

app = FastAPI(title="AI Patrol & Bandobast System")

Base.metadata.create_all(bind=engine)

app.include_router(intelligence.router)
app.include_router(alerts.router)
app.include_router(health.router)
app.include_router(video.router)


@app.get("/")
def root():
    return {"status": "AI Patrol System Running"}
