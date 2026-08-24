from sqlalchemy import Column, String, Integer, Boolean, Float
from app.database import Base


class ReliefCamp(Base):
    __tablename__ = "relief_camps"

    id = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False)
    location = Column(String, nullable=False)
    status = Column(String, nullable=False)  # Normal, Critical, Overcrowded
    occupancy = Column(Integer, default=0)
    capacity = Column(Integer, default=0)
    food_days = Column(Integer, default=0)
    food_critical = Column(Boolean, default=False)
    water_days = Column(Integer, default=0)
    water_critical = Column(Boolean, default=False)
    meds_status = Column(String, default="Adequate")  # Adequate, Low, Critical
    lat = Column(Float, nullable=True)
    lng = Column(Float, nullable=True)
