import datetime
from sqlalchemy import Column, String, Integer, DateTime
from app.database import Base


class Mission(Base):
    __tablename__ = "missions"

    id = Column(String(50), primary_key=True, index=True)  # e.g. "MISSION-DRONE-001"
    drone_id = Column(String(50), nullable=False, default="DRONE-001")
    title = Column(String(255), nullable=False)
    target_area = Column(String(255), nullable=False)
    status = Column(String(50), nullable=False, default="Active Mission")  # 'Active Mission' | 'Scheduled' | 'Pending Approval' | 'Completed'
    assigned_time = Column(String(50), nullable=False, default="13:45 UTC")
    waypoints_completed = Column(Integer, nullable=False, default=14)
    waypoints_total = Column(Integer, nullable=False, default=16)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
