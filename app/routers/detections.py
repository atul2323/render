from fastapi import APIRouter

router = APIRouter(prefix="/api/detections", tags=["Detections"])


@router.get("")
async def get_latest_detections():
    return {
        "total_persons": 7,
        "status": "Active Survey",
        "water_risk": "High",
        "detections": [
            {
                "id": "DET-01",
                "label": "Person (Stranded)",
                "confidence": 0.94,
                "box": {"x": 200, "y": 140, "w": 60, "h": 110},
                "coordinates": "28.6141° N, 77.2093° E",
            },
            {
                "id": "DET-02",
                "label": "Person (Rooftop)",
                "confidence": 0.88,
                "box": {"x": 340, "y": 210, "w": 55, "h": 95},
                "coordinates": "28.6138° N, 77.2088° E",
            },
        ],
    }


@router.get("/{mission_id}")
async def get_mission_detections(mission_id: str):
    return await get_latest_detections()
