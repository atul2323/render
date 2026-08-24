import datetime
from sqlalchemy import Column, String, Integer, Float, Boolean, DateTime
from app.database import Base


class WaterLevel(Base):
    __tablename__ = "water_levels"

    id = Column(String(50), primary_key=True, index=True)
    sector = Column(String(50), nullable=False, default="Sector 7")
    timestamp = Column(String(50), nullable=False)
    level_m = Column(Float, nullable=False)
    is_predicted = Column(Boolean, nullable=False, default=False)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)


class InundationMilestone(Base):
    __tablename__ = "inundation_milestones"

    id = Column(String(50), primary_key=True, index=True)
    time = Column(String(50), nullable=False)  # '15:00'
    title = Column(String(255), nullable=False)
    description = Column(String(500), nullable=False)
    severity = Column(String(50), nullable=False)  # 'CRITICAL' | 'WARNING' | 'MONITOR'
    created_at = Column(DateTime, default=datetime.datetime.utcnow)


class MeteoTelemetry(Base):
    __tablename__ = "meteo_telemetry"

    id = Column(String(50), primary_key=True, index=True)
    sector = Column(String(50), nullable=False, default="Sector 7")
    rainfall_mm = Column(Float, nullable=False, default=45.0)
    river_discharge_m3s = Column(Integer, nullable=False, default=12000)
    soil_saturation_pct = Column(Integer, nullable=False, default=95)
    breach_likelihood_pct = Column(Integer, nullable=False, default=87)
    evacuation_required_pct = Column(Integer, nullable=False, default=92)
    power_grid_failure_pct = Column(Integer, nullable=False, default=45)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
