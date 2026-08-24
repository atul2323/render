from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.database import get_db
from app.models.detection import Detection
from app.schemas.detection import DetectionSummary

router = APIRouter(prefix="/api/detections", tags=["Detections & Analysis"])


@router.get("", response_model=DetectionSummary)
async def get_latest_detections(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Detection).order_by(Detection.created_at.desc()))
    detection = result.scalars().first()
    if detection:
        return detection

    return DetectionSummary(
        mission_id="MISSION-DRONE-001",
        victims_count=7,
        boats_count=2,
        vehicles_count=4,
        obstacles_count=3,
        water_coverage_pct=68,
        submerged_roads=3,
        road_blockages=2,
        ai_model="YOLOv8-Disaster-v4.2",
        confidence_pct=92.8,
    )


@router.get("/{mission_id}", response_model=DetectionSummary)
async def get_mission_detections(mission_id: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Detection).where(Detection.mission_id == mission_id))
    detection = result.scalars().first()
    if detection:
        return detection
    return await get_latest_detections(db)
