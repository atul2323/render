from pydantic import BaseModel, ConfigDict


class DroneTelemetry(BaseModel):
    id: str
    name: str
    battery_pct: int
    altitude_m: int
    speed_kmh: int
    lat: float
    lng: float
    signal_pct: int
    status: str
    target_area: str

    model_config = ConfigDict(from_attributes=True)
