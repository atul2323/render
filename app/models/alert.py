from sqlalchemy import Column, String, DateTime, JSON
from datetime import datetime
from app.database import Base


class Alert(Base):
    __tablename__ = "alerts"

    id = Column(String, primary_key=True, index=True)
    title = Column(String, nullable=False)
    severity = Column(String, nullable=False)  # critical, severe, moderate, info
    area = Column(String, nullable=False)
    body = Column(String, nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)
    channels = Column(JSON, default=list)
