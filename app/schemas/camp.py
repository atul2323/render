from typing import Optional
from pydantic import BaseModel, ConfigDict, Field


class CampResponse(BaseModel):
    id: str
    name: str
    location: str
    status: str  # 'Critical' | 'Warning' | 'Stable'
    occupancy: int
    capacity: int
    foodDays: str = Field(validation_alias="food_days", serialization_alias="foodDays")
    foodCritical: Optional[bool] = Field(default=False, validation_alias="food_critical", serialization_alias="foodCritical")
    waterDays: str = Field(validation_alias="water_days", serialization_alias="waterDays")
    waterCritical: Optional[bool] = Field(default=False, validation_alias="water_critical", serialization_alias="waterCritical")
    medsStatus: str = Field(validation_alias="meds_status", serialization_alias="medsStatus")  # 'Low' | 'Ok' | 'Adequate'
    personnel: int

    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True,
    )


class CampCreate(BaseModel):
    id: Optional[str] = None
    name: str
    location: str
    status: str = "Stable"
    occupancy: int = 0
    capacity: int = 1000
    foodDays: str = "5 Days"
    foodCritical: Optional[bool] = False
    waterDays: str = "5 Days"
    waterCritical: Optional[bool] = False
    medsStatus: str = "Ok"
    personnel: int = 10
