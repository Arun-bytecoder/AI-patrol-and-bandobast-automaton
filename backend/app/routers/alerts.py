from fastapi import APIRouter
from app.db import SessionLocal
from app.models.event import Event

router = APIRouter(prefix="/alerts")

@router.get("/")
def get_alerts():
    db = SessionLocal()
    events = (
        db.query(Event)
        .order_by(Event.timestamp.desc())
        .limit(10)
        .all()
    )
    db.close()
    return events
