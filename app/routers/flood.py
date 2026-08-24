from fastapi import APIRouter
from typing import List, Optional

router = APIRouter(prefix="/api/flood", tags=["Flood Predictions"])


@router.get("/water-levels")
async def get_water_levels(sector: Optional[str] = "Sector 7"):
    return [
        {"time": "00:00", "level": 1.8},
        {"time": "04:00", "level": 2.1},
        {"time": "08:00", "level": 2.5},
        {"time": "12:00", "level": 3.2},
        {"time": "16:00", "level": 3.8},
        {"time": "20:00", "level": 4.1},
    ]


@router.get("/predictions")
async def get_flood_predictions():
    return [
        {
            "id": "PRED-01",
            "sector": "Sector 4",
            "predicted_time": "+3 Hours",
            "water_level": 3.8,
            "risk_level": "Severe",
            "affected_pop": "1,400",
            "inundation_percentage": 78,
        },
        {
            "id": "PRED-02",
            "sector": "Sector 7",
            "predicted_time": "+6 Hours",
            "water_level": 4.2,
            "risk_level": "Critical",
            "affected_pop": "3,200",
            "inundation_percentage": 92,
        },
        {
            "id": "PRED-03",
            "sector": "Sector 12",
            "predicted_time": "+12 Hours",
            "water_level": 2.9,
            "risk_level": "Moderate",
            "affected_pop": "800",
            "inundation_percentage": 54,
        },
    ]


@router.get("/meteo")
async def get_meteo_data(sector: Optional[str] = "Sector 7"):
    return {
        "sector": sector,
        "rainfall_rate": 14.5,
        "wind_speed": 22.0,
        "soil_saturation": 88.0,
        "river_discharge": "12,400 m³/s",
    }
