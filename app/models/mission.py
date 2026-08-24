from sqlalchemy import Column, String, Integer, Float, DateTime
from datetime import datetime
from app.database import Base


class Drone(Base):
    __tablename__ = "drones"

    id = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False)
    status = Column(String, default="Active")
    battery = Column(Integer, default=100)
    altitude = Column(Float, default=120.0)
    speed = Column(Float, default=15.0)
    lat = Column(Float, default=28.6139)
    lng = Column(Float, default=77.2090)


class DroneMission(Base):
    __tablename__ = "drone_missions"

    id = Column(String, primary_key=True, index=True)
    drone_id = Column(String, default="DRONE-001")
    title = Column(String, nullable=False)
    sector = Column(String, nullable=False)
    status = Column(String, default="Scheduled")  # Active, Scheduled, Completed, Standby
    scheduled_time = Column(String, nullable=True)
    detections_count = Column(Integer, default=0)
    battery = Column(Integer, default=95)
    altitude = Column(Float, default=120.0)
    speed = Column(Float, default=14.5)
    eta = Column(String, default="18 mins")
