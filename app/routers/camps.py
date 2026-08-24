import random
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.database import get_db
from app.models.camp import Camp
from app.schemas.camp import CampResponse, CampCreate

router = APIRouter(prefix="/api/camps", tags=["Relief Camps"])


@router.get("", response_model=List[CampResponse])
async def list_camps(
    status: Optional[str] = None,
    db: AsyncSession = Depends(get_db)
):
    query = select(Camp).order_by(Camp.created_at.asc())
    if status and status.lower() != "all":
        query = query.where(Camp.status.ilike(status))

    result = await db.execute(query)
    return result.scalars().all()


@router.get("/{camp_id}", response_model=CampResponse)
async def get_camp(camp_id: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Camp).where(Camp.id == camp_id))
    camp = result.scalars().first()
    if not camp:
        raise HTTPException(status_code=404, detail="Relief camp not found")
    return camp


@router.post("", response_model=CampResponse, status_code=201)
async def create_camp(payload: CampCreate, db: AsyncSession = Depends(get_db)):
    camp_id = payload.id or f"camp-{random.randint(10, 999)}"
    camp = Camp(
        id=camp_id,
        name=payload.name,
        location=payload.location,
        status=payload.status,
        occupancy=payload.occupancy,
        capacity=payload.capacity,
        food_days=payload.foodDays,
        food_critical=payload.foodCritical or False,
        water_days=payload.waterDays,
        water_critical=payload.waterCritical or False,
        meds_status=payload.medsStatus,
        personnel=payload.personnel,
    )
    db.add(camp)
    await db.commit()
    await db.refresh(camp)
    return camp
