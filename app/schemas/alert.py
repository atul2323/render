from typing import Optional, List
from pydantic import BaseModel, ConfigDict


class AlertBase(BaseModel):
    title: str
    severity: str  # 'Critical' | 'Warning' | 'Info'
    area: str
    body: str


class AlertCreate(AlertBase):
    channels: Optional[List[str]] = ["SMS", "App Push"]


class AlertResponse(BaseModel):
    id: str
    title: str
    severity: str
    area: str
    time: str
    reach: str
    body: str

    model_config = ConfigDict(from_attributes=True)
