from typing import List, Optional
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.database import get_db
from app.models.flood import WaterLevel, InundationMilestone, MeteoTelemetry
from app.schemas.flood import WaterLevelPoint, PredictionMilestone, MeteoData

router = APIRouter(prefix="/api/flood", tags=["Flood Progression & Prediction"])


@router.get("/water-levels", response_model=List[WaterLevelPoint])
async def get_water_levels(
    sector: Optional[str] = "Sector 7",
    db: AsyncSession = Depends(get_db)
):
    query = select(WaterLevel).where(WaterLevel.sector == sector).order_by(WaterLevel.id.asc())
    result = await db.execute(query)
    levels = result.scalars().all()
    if levels:
        return levels

    # Default fallback data points
    return [
        WaterLevelPoint(id="wl-1", sector="Sector 7", timestamp="00:00", level_m=1.2, is_predicted=False),
        WaterLevelPoint(id="wl-2", sector="Sector 7", timestamp="04:00", level_m=1.5, is_predicted=False),
        WaterLevelPoint(id="wl-3", sector="Sector 7", timestamp="08:00", level_m=2.1, is_predicted=False),
        WaterLevelPoint(id="wl-4", sector="Sector 7", timestamp="12:00", level_m=2.8, is_predicted=False),
        WaterLevelPoint(id="wl-5", sector="Sector 7", timestamp="14:30", level_m=3.2, is_predicted=False),
        WaterLevelPoint(id="wl-6", sector="Sector 7", timestamp="16:00", level_m=3.7, is_predicted=True),
        WaterLevelPoint(id="wl-7", sector="Sector 7", timestamp="20:00", level_m=4.2, is_predicted=True),
        WaterLevelPoint(id="wl-8", sector="Sector 7", timestamp="00:00+1", level_m=4.5, is_predicted=True),
    ]


@router.get("/predictions", response_model=List[PredictionMilestone])
async def get_prediction_milestones(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(InundationMilestone).order_by(InundationMilestone.time.asc()))
    milestones = result.scalars().all()
    if milestones:
        return milestones

    return [
        PredictionMilestone(
            id="ms-1",
            time="15:00",
            title="Sector 7 Flood Barrier Breach",
            description="Water predicted to exceed levee height by 0.3m. Immediate sector evacuation recommended.",
            severity="CRITICAL"
        ),
        PredictionMilestone(
            id="ms-2",
            time="16:30",
            title="Main St Submersion Risk",
            description="Projected 0.5m standing water on primary arterial route. Reroute emergency vehicles.",
            severity="WARNING"
        ),
        PredictionMilestone(
            id="ms-3",
            time="20:00",
            title="Secondary Levee Stress Test",
            description="Peak flow expected at North Dam. Structural integrity monitoring recommended.",
            severity="MONITOR"
        )
    ]


@router.get("/meteo", response_model=MeteoData)
async def get_meteo_telemetry(
    sector: Optional[str] = "Sector 7",
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(select(MeteoTelemetry).where(MeteoTelemetry.sector == sector))
    telemetry = result.scalars().first()
    if telemetry:
        return telemetry

    return MeteoData(
        sector="Sector 7",
        rainfall_mm=45.0,
        river_discharge_m3s=12000,
        soil_saturation_pct=95,
        breach_likelihood_pct=87,
        evacuation_required_pct=92,
        power_grid_failure_pct=45
    )
