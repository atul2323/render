import datetime
import random
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, or_
from app.database import get_db
from app.models.incident import Incident
from app.schemas.incident import IncidentRecordResponse, IncidentCreate

router = APIRouter(prefix="/api/incidents", tags=["Incidents"])


@router.get("", response_model=List[IncidentRecordResponse])
async def list_incidents(
    search: Optional[str] = None,
    status: Optional[str] = None,
    severity: Optional[str] = None,
    db: AsyncSession = Depends(get_db)
):
    query = select(Incident).order_by(Incident.created_at.desc())

    if search:
        term = f"%{search}%"
        query = query.where(
            or_(
                Incident.id.ilike(term),
                Incident.sector.ilike(term),
                Incident.type.ilike(term)
            )
        )

    if status and status.lower() != "all":
        query = query.where(Incident.status.ilike(status))

    if severity and severity.lower() != "all":
        query = query.where(Incident.severity.ilike(severity))

    result = await db.execute(query)
    return result.scalars().all()


@router.get("/{incident_id}", response_model=IncidentRecordResponse)
async def get_incident(incident_id: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Incident).where(Incident.id == incident_id))
    incident = result.scalars().first()
    if not incident:
        raise HTTPException(status_code=404, detail="Incident not found")
    return incident


@router.post("", response_model=IncidentRecordResponse, status_code=201)
async def create_incident(payload: IncidentCreate, db: AsyncSession = Depends(get_db)):
    date_str = payload.date or datetime.datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC")
    inc_id = f"INC-{datetime.datetime.utcnow().strftime('%Y-%m%d')}-{random.randint(10, 99)}"

    incident = Incident(
        id=inc_id,
        date=date_str,
        sector=payload.sector,
        type=payload.type,
        severity=payload.severity,
        victims=payload.victims,
        status=payload.status,
    )
    db.add(incident)
    await db.commit()
    await db.refresh(incident)
    return incident
