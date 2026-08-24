from pydantic import BaseModel, ConfigDict


class WaterLevelPoint(BaseModel):
    id: str
    sector: str
    timestamp: str
    level_m: float
    is_predicted: bool

    model_config = ConfigDict(from_attributes=True)


class PredictionMilestone(BaseModel):
    id: str
    time: str
    title: str
    description: str
    severity: str

    model_config = ConfigDict(from_attributes=True)


class MeteoData(BaseModel):
    sector: str
    rainfall_mm: float
    river_discharge_m3s: int
    soil_saturation_pct: int
    breach_likelihood_pct: int
    evacuation_required_pct: int
    power_grid_failure_pct: int

    model_config = ConfigDict(from_attributes=True)
