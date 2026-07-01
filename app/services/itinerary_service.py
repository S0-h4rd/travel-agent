from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models import Conversation, Message, Itinerary


async def get_or_create_conversation(db: AsyncSession, conversation_id: str | None) -> Conversation:
    if conversation_id:
        result = await db.execute(select(Conversation).where(Conversation.id == conversation_id))
        conv = result.scalar_one_or_none()
        if conv:
            return conv
    conv = Conversation()
    db.add(conv)
    await db.flush()
    await db.refresh(conv)
    return conv


async def add_message(db: AsyncSession, conversation_id: str, role: str, content: str, **kwargs):
    msg = Message(conversation_id=conversation_id, role=role, content=content, **kwargs)
    db.add(msg)
    await db.flush()


async def save_itinerary(db: AsyncSession, conversation_id: str, data: dict) -> Itinerary:
    it = Itinerary(
        conversation_id=conversation_id,
        title=data.get("title", ""),
        destination=data.get("destination", ""),
        start_date=data.get("start_date"),
        end_date=data.get("end_date"),
        duration_days=data.get("duration_days"),
        budget=data.get("budget"),
        travelers=data.get("travelers"),
        interests=data.get("interests"),
        days=data.get("days", []),
        total_budget=data.get("total_budget"),
        tips=data.get("tips"),
    )
    db.add(it)
    await db.flush()
    await db.refresh(it)
    return it
