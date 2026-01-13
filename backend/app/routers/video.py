from fastapi import APIRouter
from pathlib import Path

from app.services.video_processor import extract_frames
from app.services.detection_service import detect_people
from app.services.crowd_service import classify_crowd
from app.db import SessionLocal
from app.models.event import Event
from app.llm.embedder import embed_event
from app.llm.vector_store import add_event_embedding
from app.config import DEMO_MODE

router = APIRouter(prefix="/video")

VIDEO_PATH = Path(__file__).resolve().parent.parent / "data/sample_videos/synthetic_crowd_test.mp4"


@router.post("/analyze")
def analyze_video(video_path: str = None):
    path = video_path or str(VIDEO_PATH)
    db = SessionLocal()
    events_created = 0
    last_event_data = None

    try:
        # Always extract frames (even in demo, for future use)
        frames = extract_frames(path)

        if DEMO_MODE:
            # 🔹 DEMO MODE: Force alert
            count = 15
            level = "HIGH"
            alert = "High crowd density detected (DEMO MODE)"

            event = Event(
                event_type="CROWD",
                people_count=count,
                crowd_level=level,
                alert=alert
            )

            db.add(event)
            db.commit()
            db.refresh(event)

            embedding = embed_event(event)
            add_event_embedding(event.id, embedding)

            events_created = 1
            last_event_data = {
                "people_count": count,
                "crowd_level": level,
                "alert": alert
            }

        else:
            # 🔹 REAL MODE
            for frame in frames:
                count = detect_people(frame)
                level = classify_crowd(count)
                alert = None

                if level == "HIGH":
                    alert = "High crowd density detected"

                    event = Event(
                        event_type="CROWD",
                        people_count=count,
                        crowd_level=level,
                        alert=alert
                    )

                    db.add(event)
                    db.commit()
                    db.refresh(event)

                    embedding = embed_event(event)
                    add_event_embedding(event.id, embedding)

                    events_created += 1
                    last_event_data = {
                        "people_count": count,
                        "crowd_level": level,
                        "alert": alert
                    }

        return {
            "status": "analysis_complete",
            "demo_mode": DEMO_MODE,
            "frames_processed": len(frames),
            "events_generated": events_created,
            "last_event": last_event_data
        }

    finally:
        db.close()
