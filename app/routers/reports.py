from fastapi import APIRouter
from datetime import datetime

router = APIRouter(prefix="/api/reports", tags=["Reports"])


@router.get("/latest")
async def get_latest_sitrep():
    return {
        "doc_id": "DOC-ID: SITREP-2023-1027-12",
        "title": "FLOOD SITUATION REPORT - Sector 12",
        "generated_at": datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC"),
        "source": "SKY GUARDIANS Automated Telemetry",
        "parameters": {
            "water_coverage": "68% Total Inundation",
            "victims_detected": "7 Persons Stranded (Sector 12 North)",
            "road_blockages": "2 Major Arterial Routes Blocked (Highway 4, Bridge Rd)",
            "submerged_roads": "3 Primary Intersections (>0.8m Depth)",
            "bridge_structural_status": "Structural Risk Detected · Flow Shear 12k m³/s",
            "nearest_relief_camp": "Camp Alpha / Sector 14 Shelter (2.4 km)",
            "available_rescue_boats": "2 Active Units Ready for Dispatch",
        },
        "status": "VERIFIED & ARCHIVED",
    }
