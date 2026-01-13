from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class Event(Base):
    __tablename__ = "events"
    id = Column(Integer, primary_key=True, index=True)
    event_type = Column(String, index=True)
    people_count = Column(Integer)
    crowd_level = Column(String)
    alert = Column(String)
    timestamp = Column(DateTime, default=datetime.utcnow)


