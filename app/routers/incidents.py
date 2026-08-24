import uuid
from typing import List, Optional
from datetime import datetime
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, or_

from app.database import get_db
from app.models.incident import Incident
from app.schemas import IncidentBase, IncidentCreate

router = APIRouter(prefix="/api/incidents", tags=["Incidents"])


@router.get("", response_model=List[IncidentBase])
async def get_incidents(
    search: Optional[str] = None,
    status: Optional[str] = None,
    severity: Optional[str] = None,
    db: AsyncSession = Depends(get_db),
):
    query = select(Incident).order_by(Incident.timestamp.desc())
    if search:
        query = query.where(
            or_(
                Incident.title.ilike(f"%{search}%"),
                Incident.sector.ilike(f"%{search}%"),
                Incident.id.ilike(f"%{search}%"),
            )
        )
    if status and status.lower() != "all":
        query = query.where(Incident.status.ilike(status))
    if severity and severity.lower() != "all":
        query = query.where(Incident.severity.ilike(severity))

    result = await db.execute(query)
    return result.scalars().all()


@router.post("", response_model=IncidentBase)
async def create_incident(inc_in: IncidentCreate, db: AsyncSession = Depends(get_db)):
    new_id = f"INC-{str(uuid.uuid4())[:4].upper()}"
    incident = Incident(
        id=new_id,
        title=inc_in.title,
        timestamp=datetime.utcnow(),
        sector=inc_in.sector,
        severity=inc_in.severity,
        status=inc_in.status,
        assigned_team=inc_in.assigned_team,
        victims=inc_in.victims,
    )
    db.add(incident)
    await db.commit()
    await db.refresh(incident)
    return incident
