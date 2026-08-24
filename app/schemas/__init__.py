from pydantic import BaseModel, ConfigDict, Field
from typing import List, Optional, Any
from datetime import datetime


class AlertBase(BaseModel):
    title: str
    severity: str
    area: str
    body: str
    channels: Optional[List[str]] = []


class AlertCreate(AlertBase):
    pass


class AlertResponse(AlertBase):
    id: str
    timestamp: datetime

    model_config = ConfigDict(from_attributes=True)


class CampBase(BaseModel):
    id: str
    name: str
    location: str
    status: str
    occupancy: int
    capacity: int
    foodDays: int = Field(alias="food_days", serialization_alias="foodDays")
    foodCritical: bool = Field(alias="food_critical", serialization_alias="foodCritical")
    waterDays: int = Field(alias="water_days", serialization_alias="waterDays")
    waterCritical: bool = Field(alias="water_critical", serialization_alias="waterCritical")
    medsStatus: str = Field(alias="meds_status", serialization_alias="medsStatus")
    lat: Optional[float] = None
    lng: Optional[float] = None

    model_config = ConfigDict(from_attributes=True, populate_by_name=True)


class CampCreate(BaseModel):
    name: str
    location: str
    status: str = "Normal"
    occupancy: int = 0
    capacity: int = 500
    foodDays: int = 5
    foodCritical: bool = False
    waterDays: int = 5
    waterCritical: bool = False
    medsStatus: str = "Adequate"
    lat: Optional[float] = None
    lng: Optional[float] = None


class UnitBase(BaseModel):
    id: str
    name: str
    type: str
    location: str
    status: str
    personnel: int

    model_config = ConfigDict(from_attributes=True)


class UnitUpdate(BaseModel):
    name: Optional[str] = None
    type: Optional[str] = None
    location: Optional[str] = None
    status: Optional[str] = None
    personnel: Optional[int] = None


class IncidentBase(BaseModel):
    id: str
    title: str
    timestamp: datetime
    sector: str
    severity: str
    status: str
    assigned_team: Optional[str] = None
    victims: int = 0

    model_config = ConfigDict(from_attributes=True)


class IncidentCreate(BaseModel):
    title: str
    sector: str
    severity: str = "Medium"
    status: str = "Active"
    assigned_team: Optional[str] = None
    victims: int = 0


class MissionResponse(BaseModel):
    id: str
    drone_id: str
    title: str
    sector: str
    status: str
    scheduled_time: Optional[str] = None
    detections_count: int = 0
    battery: int = 95
    altitude: float = 120.0
    speed: float = 14.5
    eta: str = "18 mins"

    model_config = ConfigDict(from_attributes=True)


class MissionCreate(BaseModel):
    drone_id: str = "DRONE-001"
    title: str
    sector: str
    status: str = "Scheduled"
    scheduled_time: Optional[str] = "14:00"
    battery: int = 100
    altitude: float = 120.0
    speed: float = 15.0
    eta: str = "20 mins"


class DashboardStats(BaseModel):
    water_coverage: float = 68.0
    victims_detected: int = 7
    road_blockages: int = 2
    submerged_roads: int = 3
    rescue_boats_available: int = 2
    active_drones: int = 3
    critical_camps: int = 1


class FieldResources(BaseModel):
    boats_ready: int = 2
    medevac_units: int = 1
    personnel_deployed: int = 18
    air_drop_kits: int = 45


class DetectionSummary(BaseModel):
    total_persons: int = 7
    status: str = "Active Survey"
    water_risk: str = "High"
    detections: List[Any] = []
