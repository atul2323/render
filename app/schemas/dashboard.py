from pydantic import BaseModel


class DashboardStats(BaseModel):
    water_coverage_pct: int
    victims_detected: int
    road_blockages: int
    submerged_roads: int
    boats_available: int


class FieldResources(BaseModel):
    rescue_boats: int
    life_jackets: int
    medical_kits: int
