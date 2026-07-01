from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from langchain_core.messages import HumanMessage, AIMessage
from app.database import get_db
from app.models import Message
from app.schemas import ChatRequest, ChatResponse, ItineraryOut
from app.services.itinerary_service import get_or_create_conversation, add_message, save_itinerary
from app.agent.graph import build_travel_graph

import logging

logger = logging.getLogger(__name__)

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
async def chat(req: ChatRequest, db: AsyncSession = Depends(get_db)):
    try:
        conversation = await get_or_create_conversation(db, req.conversation_id)
        await add_message(db, conversation.id, "user", req.message)

        messages = []
        result = await db.execute(
            select(Message).where(Message.conversation_id == conversation.id).order_by(Message.created_at)
        )
        for msg in result.scalars().all():
            if msg.role == "user":
                messages.append(HumanMessage(content=msg.content))
            elif msg.role == "assistant":
                messages.append(AIMessage(content=msg.content))

        graph = build_travel_graph()
        final_state = await graph.ainvoke({"messages": messages, "conversation_id": conversation.id})

        if final_state.get("clarification"):
            await add_message(db, conversation.id, "assistant", final_state["clarification"])
            await db.commit()
            return ChatResponse(
                type="clarification",
                conversation_id=conversation.id,
                clarification=final_state["clarification"],
                missing_fields=final_state.get("missing_fields"),
            )

        itinerary_data = final_state["itinerary"]
        itinerary = await save_itinerary(db, conversation.id, itinerary_data)
        summary = f"已为您生成「{itinerary_data.get('title', '行程')}」"
        await add_message(db, conversation.id, "assistant", summary)
        await db.commit()

        return ChatResponse(
            type="itinerary",
            conversation_id=conversation.id,
            itinerary=ItineraryOut.model_validate(itinerary),
        )
    except Exception as exc:
        logger.exception("Chat processing failed")
        raise HTTPException(status_code=500, detail="处理请求时出错，请稍后重试")
