from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from app.database import get_db
from app.models import Alert, ReliefCamp, RescueUnit, Incident
from app.schemas import DashboardStats, FieldResources

router = APIRouter(prefix="/api/dashboard", tags=["Dashboard"])


@router.get("/stats", response_model=DashboardStats)
async def get_dashboard_stats(db: AsyncSession = Depends(get_db)):
    crit_camps = await db.scalar(
        select(func.count()).select_from(ReliefCamp).where(ReliefCamp.status == "Critical")
    )
    return DashboardStats(
        water_coverage=68.0,
        victims_detected=7,
        road_blockages=2,
        submerged_roads=3,
        rescue_boats_available=2,
        active_drones=3,
        critical_camps=crit_camps or 1,
    )


@router.get("/resources", response_model=FieldResources)
async def get_field_resources(db: AsyncSession = Depends(get_db)):
    total_personnel = await db.scalar(
        select(func.sum(RescueUnit.personnel)).select_from(RescueUnit)
    )
    return FieldResources(
        boats_ready=2,
        medevac_units=1,
        personnel_deployed=int(total_personnel or 18),
        air_drop_kits=45,
    )
