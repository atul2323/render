from sqlalchemy import Column, String, Float, JSON
from app.database import Base


class Detection(Base):
    __tablename__ = "detections"

    id = Column(String, primary_key=True, index=True)
    mission_id = Column(String, nullable=False)
    timestamp = Column(String, nullable=False)
    person_count = Column(String, default="0")
    infrastructure_status = Column(String, default="Normal")
    water_risk_index = Column(String, default="Low")
    bounding_boxes = Column(JSON, default=list)


class FloodPrediction(Base):
    __tablename__ = "flood_predictions"

    id = Column(String, primary_key=True, index=True)
    sector = Column(String, nullable=False)
    predicted_time = Column(String, nullable=False)
    water_level = Column(Float, default=0.0)
    risk_level = Column(String, default="Moderate")
    affected_pop = Column(String, default="0")
    inundation_percentage = Column(Float, default=0.0)
