from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.database import get_db
from app.models import Itinerary
from app.schemas import ItineraryOut

router = APIRouter()


@router.get("/itineraries", response_model=list[ItineraryOut])
async def list_itineraries(conversation_id: str, db: AsyncSession = Depends(get_db)):
    if not conversation_id:
        raise HTTPException(status_code=400, detail="conversation_id is required")
    result = await db.execute(
        select(Itinerary).where(Itinerary.conversation_id == conversation_id).order_by(Itinerary.created_at.desc())
    )
    return result.scalars().all()
