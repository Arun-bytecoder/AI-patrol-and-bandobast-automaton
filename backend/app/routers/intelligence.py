from fastapi import APIRouter
from app.db import SessionLocal
from app.models.event import Event
from app.llm.embedder import embed_event
from app.llm.vector_store import search_similar_events
from app.llm.summarizer import generate_patrol_intelligence

router = APIRouter(prefix="/intelligence")


@router.get("/summary")
def get_patrol_intelligence():
    db = SessionLocal()

    recent_events = (
        db.query(Event)
        .order_by(Event.timestamp.desc())
        .limit(5)
        .all()
    )

    if not recent_events:
        db.close()
        return {
            "message": "No sufficient events available for intelligence generation."
        }

    latest_event = recent_events[0]
    query_embedding = embed_event(latest_event)

    similar_event_ids = search_similar_events(query_embedding)

    similar_events = (
        db.query(Event)
        .filter(Event.id.in_(similar_event_ids))
        .all()
    )

    intelligence = generate_patrol_intelligence(similar_events)

    db.close()
    return intelligence
