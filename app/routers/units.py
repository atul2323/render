import uuid
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.database import get_db
from app.models.unit import RescueUnit
from app.schemas import UnitBase, UnitUpdate

router = APIRouter(prefix="/api/units", tags=["Units"])


@router.get("", response_model=List[UnitBase])
async def get_units(status: Optional[str] = None, db: AsyncSession = Depends(get_db)):
    query = select(RescueUnit)
    if status and status.lower() != "all":
        query = query.where(RescueUnit.status.ilike(status))
    result = await db.execute(query)
    return result.scalars().all()


@router.patch("/{unit_id}", response_model=UnitBase)
async def update_unit(unit_id: str, updates: UnitUpdate, db: AsyncSession = Depends(get_db)):
    unit = await db.get(RescueUnit, unit_id)
    if not unit:
        raise HTTPException(status_code=404, detail="Unit not found")

    update_data = updates.model_dump(exclude_unset=True)
    for field, val in update_data.items():
        setattr(unit, field, val)

    await db.commit()
    await db.refresh(unit)
    return unit
