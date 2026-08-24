from typing import Optional
from pydantic import BaseModel, ConfigDict


class IncidentRecordResponse(BaseModel):
    id: str
    date: str
    sector: str
    type: str
    severity: str  # 'Critical' | 'Warning' | 'Moderate'
    victims: int
    status: str  # 'Resolved' | 'Under Action' | 'Archived'

    model_config = ConfigDict(from_attributes=True)


class IncidentCreate(BaseModel):
    sector: str
    type: str
    severity: str = "Moderate"
    victims: int = 0
    status: str = "Under Action"
    date: Optional[str] = None
