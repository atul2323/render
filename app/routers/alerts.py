import uuid
from typing import List, Optional
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.database import get_db
from app.models.alert import Alert
from app.schemas import AlertResponse, AlertCreate
from app.services.telemetry_engine import manager

router = APIRouter(prefix="/api/alerts", tags=["Alerts"])


@router.get("", response_model=List[AlertResponse])
async def get_alerts(severity: Optional[str] = None, db: AsyncSession = Depends(get_db)):
    query = select(Alert).order_by(Alert.timestamp.desc())
    if severity and severity.lower() != "all":
        query = query.where(Alert.severity.ilike(severity))
    result = await db.execute(query)
    return result.scalars().all()


@router.post("", response_model=AlertResponse)
async def create_alert(alert_in: AlertCreate, db: AsyncSession = Depends(get_db)):
    new_id = f"ALT-{str(uuid.uuid4())[:4].upper()}"
    alert = Alert(
        id=new_id,
        title=alert_in.title,
        severity=alert_in.severity,
        area=alert_in.area,
        body=alert_in.body,
        timestamp=datetime.utcnow(),
        channels=alert_in.channels or ["SMS Broadcast", "CAP Siren"],
    )
    db.add(alert)
    await db.commit()
    await db.refresh(alert)

    # Broadcast via WebSocket to all connected clients
    await manager.broadcast_alert({
        "event": "new_alert",
        "id": alert.id,
        "title": alert.title,
        "severity": alert.severity,
        "area": alert.area,
        "body": alert.body,
        "timestamp": alert.timestamp.isoformat(),
    })

    return alert
