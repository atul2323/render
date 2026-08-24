import datetime
from sqlalchemy import Column, String, Integer, Boolean, DateTime
from app.database import Base


class Camp(Base):
    __tablename__ = "camps"

    id = Column(String(50), primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    location = Column(String(255), nullable=False)
    status = Column(String(50), nullable=False)  # 'Critical' | 'Warning' | 'Stable'
    occupancy = Column(Integer, nullable=False, default=0)
    capacity = Column(Integer, nullable=False, default=1000)
    food_days = Column(String(50), nullable=False, default="5 Days")
    food_critical = Column(Boolean, default=False)
    water_days = Column(String(50), nullable=False, default="5 Days")
    water_critical = Column(Boolean, default=False)
    meds_status = Column(String(50), nullable=False, default="Ok")  # 'Low' | 'Ok' | 'Adequate'
    personnel = Column(Integer, nullable=False, default=0)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
