import random
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.database import get_db
from app.models.unit import Unit
from app.schemas.unit import UnitResponse, UnitCreate, UnitUpdate

router = APIRouter(prefix="/api/units", tags=["Rescue Units"])


@router.get("", response_model=List[UnitResponse])
async def list_units(
    status: Optional[str] = None,
    db: AsyncSession = Depends(get_db)
):
    query = select(Unit).order_by(Unit.id.asc())
    if status and status.lower() != "all":
        query = query.where(Unit.status.ilike(status))

    result = await db.execute(query)
    return result.scalars().all()


@router.get("/{unit_id}", response_model=UnitResponse)
async def get_unit(unit_id: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Unit).where(Unit.id == unit_id))
    unit = result.scalars().first()
    if not unit:
        raise HTTPException(status_code=404, detail="Rescue unit not found")
    return unit


@router.post("", response_model=UnitResponse, status_code=201)
async def create_unit(payload: UnitCreate, db: AsyncSession = Depends(get_db)):
    unit_id = f"U-{random.randint(10, 99)}"
    unit = Unit(
        id=unit_id,
        name=payload.name,
        type=payload.type,
        location=payload.location,
        status=payload.status,
        personnel=payload.personnel,
    )
    db.add(unit)
    await db.commit()
    await db.refresh(unit)
    return unit


@router.patch("/{unit_id}", response_model=UnitResponse)
async def update_unit(unit_id: str, payload: UnitUpdate, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Unit).where(Unit.id == unit_id))
    unit = result.scalars().first()
    if not unit:
        raise HTTPException(status_code=404, detail="Rescue unit not found")

    if payload.status is not None:
        unit.status = payload.status
    if payload.location is not None:
        unit.location = payload.location
    if payload.name is not None:
        unit.name = payload.name
    if payload.type is not None:
        unit.type = payload.type
    if payload.personnel is not None:
        unit.personnel = payload.personnel

    await db.commit()
    await db.refresh(unit)
    return unit
