from sqlalchemy import Column, String, Integer
from app.database import Base


class RescueUnit(Base):
    __tablename__ = "rescue_units"

    id = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False)
    type = Column(String, nullable=False)  # Special Rescue Squad, Medical Evac Unit, Amphibious Response, Aviation Rescue Team
    location = Column(String, nullable=False)
    status = Column(String, nullable=False)  # En Route, On Site, Available, Maintenance
    personnel = Column(Integer, default=4)
