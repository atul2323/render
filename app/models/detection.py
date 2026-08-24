import datetime
from sqlalchemy import Column, String, Integer, Float, DateTime
from app.database import Base


class Detection(Base):
    __tablename__ = "detections"

    id = Column(String(50), primary_key=True, index=True)
    mission_id = Column(String(50), nullable=False, default="MISSION-DRONE-001")
    victims_count = Column(Integer, nullable=False, default=7)
    boats_count = Column(Integer, nullable=False, default=2)
    vehicles_count = Column(Integer, nullable=False, default=4)
    obstacles_count = Column(Integer, nullable=False, default=3)
    water_coverage_pct = Column(Integer, nullable=False, default=68)
    submerged_roads = Column(Integer, nullable=False, default=3)
    road_blockages = Column(Integer, nullable=False, default=2)
    ai_model = Column(String(100), nullable=False, default="YOLOv8-Disaster-v4.2")
    confidence_pct = Column(Float, nullable=False, default=92.8)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
