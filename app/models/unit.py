import datetime
from sqlalchemy import Column, String, Integer, DateTime
from app.database import Base


class Unit(Base):
    __tablename__ = "units"

    id = Column(String(50), primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    type = Column(String(255), nullable=False)
    location = Column(String(255), nullable=False)
    status = Column(String(50), nullable=False)  # 'En Route' | 'On Site' | 'Available'
    personnel = Column(Integer, nullable=False, default=1)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
