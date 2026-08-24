from typing import Optional
from pydantic import BaseModel, ConfigDict


class UnitResponse(BaseModel):
    id: str
    name: str
    type: str
    location: str
    status: str  # 'En Route' | 'On Site' | 'Available'
    personnel: int

    model_config = ConfigDict(from_attributes=True)


class UnitCreate(BaseModel):
    name: str
    type: str
    location: str
    status: str = "Available"
    personnel: int = 4


class UnitUpdate(BaseModel):
    name: Optional[str] = None
    type: Optional[str] = None
    location: Optional[str] = None
    status: Optional[str] = None
    personnel: Optional[int] = None
