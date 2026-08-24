from app.routers.dashboard import router as dashboard_router
from app.routers.alerts import router as alerts_router
from app.routers.camps import router as camps_router
from app.routers.units import router as units_router
from app.routers.incidents import router as incidents_router
from app.routers.missions import router as missions_router
from app.routers.detections import router as detections_router
from app.routers.flood import router as flood_router
from app.routers.reports import router as reports_router
from app.routers.websocket import router as websocket_router

__all__ = [
    "dashboard_router",
    "alerts_router",
    "camps_router",
    "units_router",
    "incidents_router",
    "missions_router",
    "detections_router",
    "flood_router",
    "reports_router",
    "websocket_router",
]
