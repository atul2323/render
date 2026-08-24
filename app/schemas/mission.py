from typing import Optional
from pydantic import BaseModel, ConfigDict


class MissionResponse(BaseModel):
    id: str
    drone_id: str
    title: str
    target_area: str
    status: str
    assigned_time: str
    waypoints_completed: int
    waypoints_total: int

    model_config = ConfigDict(from_attributes=True)


class MissionCreate(BaseModel):
    title: str
    target_area: str
    drone_id: Optional[str] = "DRONE-001"
    status: Optional[str] = "Scheduled"
    assigned_time: Optional[str] = "15:00 UTC"
    waypoints_completed: Optional[int] = 0
    waypoints_total: Optional[int] = 16
