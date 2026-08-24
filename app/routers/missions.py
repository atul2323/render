import random
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.database import get_db
from app.models.mission import Mission
from app.models.drone import Drone
from app.schemas.mission import MissionResponse, MissionCreate
from app.schemas.drone import DroneTelemetry

router = APIRouter(prefix="/api/missions", tags=["Drone Missions"])


@router.get("", response_model=List[MissionResponse])
async def list_missions(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Mission).order_by(Mission.created_at.asc()))
    return result.scalars().all()


@router.get("/{mission_id}", response_model=MissionResponse)
async def get_mission(mission_id: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Mission).where(Mission.id == mission_id))
    mission = result.scalars().first()
    if not mission:
        raise HTTPException(status_code=404, detail="Mission not found")
    return mission


@router.get("/{mission_id}/telemetry", response_model=DroneTelemetry)
async def get_mission_telemetry(mission_id: str, db: AsyncSession = Depends(get_db)):
    # Fetch active drone telemetry for the mission
    result = await db.execute(select(Drone).where(Drone.id == "DRONE-001"))
    drone = result.scalars().first()
    if not drone:
        return DroneTelemetry(
            id="DRONE-001",
            name="Alpha Recon 1",
            battery_pct=84,
            altitude_m=120,
            speed_kmh=45,
            lat=28.61,
            lng=77.20,
            signal_pct=98,
            status="Active",
            target_area="Sector 12"
        )
    return drone


@router.post("", response_model=MissionResponse, status_code=201)
async def create_mission(payload: MissionCreate, db: AsyncSession = Depends(get_db)):
    mission_id = f"MISSION-DRONE-{random.randint(100, 999):03d}"
    mission = Mission(
        id=mission_id,
        drone_id=payload.drone_id or "DRONE-001",
        title=payload.title,
        target_area=payload.target_area,
        status=payload.status or "Scheduled",
        assigned_time=payload.assigned_time or "15:00 UTC",
        waypoints_completed=payload.waypoints_completed or 0,
        waypoints_total=payload.waypoints_total or 16,
    )
    db.add(mission)
    await db.commit()
    await db.refresh(mission)
    return mission
