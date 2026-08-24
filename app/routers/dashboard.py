from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.database import get_db
from app.models.detection import Detection
from app.schemas.dashboard import DashboardStats, FieldResources

router = APIRouter(prefix="/api/dashboard", tags=["Dashboard"])


@router.get("/stats", response_model=DashboardStats)
async def get_dashboard_stats(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Detection).order_by(Detection.created_at.desc()))
    detection = result.scalars().first()

    if detection:
        return DashboardStats(
            water_coverage_pct=detection.water_coverage_pct,
            victims_detected=detection.victims_count,
            road_blockages=detection.road_blockages,
            submerged_roads=detection.submerged_roads,
            boats_available=detection.boats_count,
        )

    # Fallback to defaults matching OperationalDashboard
    return DashboardStats(
        water_coverage_pct=68,
        victims_detected=7,
        road_blockages=2,
        submerged_roads=3,
        boats_available=2,
    )


@router.get("/resources", response_model=FieldResources)
async def get_field_resources(db: AsyncSession = Depends(get_db)):
    return FieldResources(
        rescue_boats=4,
        life_jackets=50,
        medical_kits=12,
    )
