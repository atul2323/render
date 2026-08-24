import uuid
from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.database import get_db
from app.models.mission import DroneMission
from app.schemas import MissionResponse, MissionCreate

router = APIRouter(prefix="/api/missions", tags=["Missions"])


@router.get("", response_model=List[MissionResponse])
async def get_missions(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(DroneMission))
    return result.scalars().all()


@router.get("/{mission_id}/telemetry")
async def get_mission_telemetry(mission_id: str, db: AsyncSession = Depends(get_db)):
    mission = await db.get(DroneMission, mission_id)
    return {
        "mission_id": mission_id,
        "drone_id": mission.drone_id if mission else "DRONE-001",
        "battery": mission.battery if mission else 84,
        "altitude": mission.altitude if mission else 120.0,
        "speed": mission.speed if mission else 14.5,
        "lat": 28.6139,
        "lng": 77.2090,
        "gps_status": "LOCKED (14 SAT)",
        "signal": "98%",
        "storage": "42% (64GB)",
        "mode": "AUTONOMOUS",
    }


@router.post("", response_model=MissionResponse)
async def create_mission(m_in: MissionCreate, db: AsyncSession = Depends(get_db)):
    new_id = f"MSN-{str(uuid.uuid4())[:4].upper()}"
    mission = DroneMission(
        id=new_id,
        drone_id=m_in.drone_id,
        title=m_in.title,
        sector=m_in.sector,
        status=m_in.status,
        scheduled_time=m_in.scheduled_time,
        battery=m_in.battery,
        altitude=m_in.altitude,
        speed=m_in.speed,
        eta=m_in.eta,
    )
    db.add(mission)
    await db.commit()
    await db.refresh(mission)
    return mission
