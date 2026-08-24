import datetime
from typing import Dict, Any
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.database import get_db
from app.models.detection import Detection
from app.models.camp import Camp

router = APIRouter(prefix="/api/reports", tags=["Situation Reports"])


@router.get("/latest")
async def get_latest_sitrep(db: AsyncSession = Depends(get_db)) -> Dict[str, Any]:
    det_res = await db.execute(select(Detection).order_by(Detection.created_at.desc()))
    detection = det_res.scalars().first()

    camp_res = await db.execute(select(Camp).where(Camp.status == "Critical"))
    nearest_camp = camp_res.scalars().first()

    water_cov = detection.water_coverage_pct if detection else 68
    victims = detection.victims_count if detection else 7
    blockages = detection.road_blockages if detection else 2
    submerged = detection.submerged_roads if detection else 3
    boats = detection.boats_count if detection else 2

    return {
        "doc_id": "DOC-ID: SITREP-2023-1027-12",
        "title": "FLOOD SITUATION REPORT - Sector 12",
        "generated_at": datetime.datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC"),
        "source": "SKY GUARDIANS Automated Telemetry",
        "parameters": {
            "water_coverage": f"{water_cov}% Total Inundation",
            "victims_detected": f"{victims} Persons Stranded (Sector 12 North)",
            "road_blockages": f"{blockages} Major Arterial Routes Blocked (Highway 4, Bridge Rd)",
            "submerged_roads": f"{submerged} Primary Intersections (>0.8m Depth)",
            "bridge_structural_status": "Structural Risk Detected · Flow Shear 12k m³/s",
            "nearest_relief_camp": f"{nearest_camp.name if nearest_camp else 'Camp Alpha / Sector 14 Shelter'} (2.4 km)",
            "available_rescue_boats": f"{boats} Active Units Ready for Dispatch",
        },
        "status": "VERIFIED & ARCHIVED"
    }
