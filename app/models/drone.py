import datetime
from sqlalchemy import Column, String, Integer, Float, DateTime
from app.database import Base


class Drone(Base):
    __tablename__ = "drones"

    id = Column(String(50), primary_key=True, index=True)  # e.g. "DRONE-001"
    name = Column(String(100), nullable=False)
    battery_pct = Column(Integer, nullable=False, default=100)
    altitude_m = Column(Integer, nullable=False, default=120)
    speed_kmh = Column(Integer, nullable=False, default=45)
    lat = Column(Float, nullable=False, default=28.61)
    lng = Column(Float, nullable=False, default=77.20)
    signal_pct = Column(Integer, nullable=False, default=98)
    status = Column(String(50), nullable=False, default="Active")  # 'Active' | 'Idle' | 'Charging' | 'Offline'
    target_area = Column(String(255), nullable=False, default="Sector 12")
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
