from sqlalchemy import Column, String, Integer, DateTime
from datetime import datetime
from app.database import Base


class Incident(Base):
    __tablename__ = "incidents"

    id = Column(String, primary_key=True, index=True)
    title = Column(String, nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)
    sector = Column(String, nullable=False)
    severity = Column(String, nullable=False)  # Critical, High, Medium, Low
    status = Column(String, nullable=False)    # Active, Dispatched, Resolved
    assigned_team = Column(String, nullable=True)
    victims = Column(Integer, default=0)
