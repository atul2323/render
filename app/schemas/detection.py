from pydantic import BaseModel, ConfigDict


class DetectionSummary(BaseModel):
    mission_id: str
    victims_count: int
    boats_count: int
    vehicles_count: int
    obstacles_count: int
    water_coverage_pct: int
    submerged_roads: int
    road_blockages: int
    ai_model: str
    confidence_pct: float

    model_config = ConfigDict(from_attributes=True)
