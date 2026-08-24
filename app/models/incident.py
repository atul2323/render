import datetime
from sqlalchemy import Column, String, Integer, DateTime
from app.database import Base


class Incident(Base):
    __tablename__ = "incidents"

    id = Column(String(50), primary_key=True, index=True)
    date = Column(String(100), nullable=False)  # '2023-10-27 14:45 UTC'
    sector = Column(String(255), nullable=False)
    type = Column(String(255), nullable=False)
    severity = Column(String(50), nullable=False)  # 'Critical' | 'Warning' | 'Moderate'
    victims = Column(Integer, nullable=False, default=0)
    status = Column(String(50), nullable=False)  # 'Resolved' | 'Under Action' | 'Archived'
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
