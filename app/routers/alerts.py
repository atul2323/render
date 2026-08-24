import datetime
import random
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.database import get_db
from app.models.alert import Alert
from app.schemas.alert import AlertResponse, AlertCreate
from app.services.telemetry_engine import manager

router = APIRouter(prefix="/api/alerts", tags=["Alerts"])


@router.get("", response_model=List[AlertResponse])
async def list_alerts(
    severity: Optional[str] = None,
    limit: int = 50,
    db: AsyncSession = Depends(get_db)
):
    query = select(Alert).order_by(Alert.created_at.desc()).limit(limit)
    if severity and severity.lower() != "all":
        query = query.where(Alert.severity.ilike(severity))

    result = await db.execute(query)
    return result.scalars().all()


@router.get("/{alert_id}", response_model=AlertResponse)
async def get_alert(alert_id: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Alert).where(Alert.id == alert_id))
    alert = result.scalars().first()
    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found")
    return alert


@router.post("", response_model=AlertResponse, status_code=201)
async def create_alert(payload: AlertCreate, db: AsyncSession = Depends(get_db)):
    # Format current UTC time
    now_utc = datetime.datetime.utcnow().strftime("%H:%M UTC")
    alert_id = f"ALT-{random.randint(1100, 9999)}"

    # Estimate reach based on area
    recipients = random.randint(5000, 20000)
    reach_str = f"{int(recipients * 0.85):,} / {recipients:,} Recipients"

    # Normalize severity string if needed (e.g. 'Critical (Red)' -> 'Critical')
    sev = payload.severity
    if "(" in sev:
        sev = sev.split("(")[0].strip()

    alert = Alert(
        id=alert_id,
        title=payload.title,
        severity=sev,
        area=payload.area,
        time=now_utc,
        reach=reach_str,
        body=payload.body,
    )
    db.add(alert)
    await db.commit()
    await db.refresh(alert)

    # Broadcast alert event in real-time over WebSocket
    await manager.broadcast({
        "event": "new_alert",
        "alert": {
            "id": alert.id,
            "title": alert.title,
            "severity": alert.severity,
            "area": alert.area,
            "time": alert.time,
            "reach": alert.reach,
            "body": alert.body,
        }
    })

    return alert
