import uuid
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.database import get_db
from app.models.camp import ReliefCamp
from app.schemas import CampBase, CampCreate

router = APIRouter(prefix="/api/camps", tags=["Camps"])


@router.get("", response_model=List[CampBase])
async def get_camps(status: Optional[str] = None, db: AsyncSession = Depends(get_db)):
    query = select(ReliefCamp)
    if status and status.lower() != "all":
        query = query.where(ReliefCamp.status.ilike(status))
    result = await db.execute(query)
    return result.scalars().all()


@router.post("", response_model=CampBase)
async def create_camp(camp_in: CampCreate, db: AsyncSession = Depends(get_db)):
    new_id = f"CAMP-{str(uuid.uuid4())[:4].upper()}"
    camp = ReliefCamp(
        id=new_id,
        name=camp_in.name,
        location=camp_in.location,
        status=camp_in.status,
        occupancy=camp_in.occupancy,
        capacity=camp_in.capacity,
        food_days=camp_in.foodDays,
        food_critical=camp_in.foodCritical,
        water_days=camp_in.waterDays,
        water_critical=camp_in.waterCritical,
        meds_status=camp_in.medsStatus,
        lat=camp_in.lat,
        lng=camp_in.lng,
    )
    db.add(camp)
    await db.commit()
    await db.refresh(camp)
    return camp
