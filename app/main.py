import os
import sys

# Ensure root of backend is in sys.path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.database import init_db
from app.services.telemetry_engine import telemetry_simulator
from app.routers import (
    dashboard_router,
    alerts_router,
    camps_router,
    units_router,
    incidents_router,
    missions_router,
    detections_router,
    flood_router,
    reports_router,
    websocket_router,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Initialize DB tables if they don't exist
    try:
        await init_db()
    except Exception as e:
        print(f"[Warning] Database initialization notice: {e}")

    # Start background telemetry engine simulation
    telemetry_simulator.start()
    yield


app = FastAPI(
    title="Sky Guardian API",
    description="Flood Disaster Intelligence & Autonomous Drone Telemetry Operations API",
    version="1.0.0",
    lifespan=lifespan,
)

# Setup CORS
cors_origins = settings.CORS_ORIGINS if isinstance(settings.CORS_ORIGINS, list) else ["*"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins if cors_origins != ["*"] else ["*"],
    allow_credentials=True if cors_origins != ["*"] else False,
    allow_methods=["*"],
    allow_headers=["*"],
    allow_origin_regex=r"^https?://.*" if cors_origins == ["*"] else None,
)

# Register Routers
app.include_router(dashboard_router)
app.include_router(alerts_router)
app.include_router(camps_router)
app.include_router(units_router)
app.include_router(incidents_router)
app.include_router(missions_router)
app.include_router(detections_router)
app.include_router(flood_router)
app.include_router(reports_router)
app.include_router(websocket_router)


@app.get("/health", tags=["Health"])
@app.get("/api/health", tags=["Health"])
async def health_check():
    return {
        "status": "healthy",
        "service": "Sky Guardian Backend",
        "version": "1.0.0",
        "environment": settings.ENVIRONMENT,
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=settings.PORT, reload=True)
