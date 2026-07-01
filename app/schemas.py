from typing import Any
from pydantic import BaseModel, ConfigDict, Field


class ChatRequest(BaseModel):
    conversation_id: str | None = None
    message: str = Field(..., min_length=1, max_length=2000)


class ItineraryOut(BaseModel):
    id: str
    title: str
    destination: str
    duration_days: int | None = None
    start_date: str | None = None
    end_date: str | None = None
    budget: str | None = None
    travelers: int | None = None
    interests: list[str] | None = None
    days: list[dict[str, Any]]
    total_budget: int | None = None
    tips: str | None = None

    model_config = ConfigDict(from_attributes=True)


class ChatResponse(BaseModel):
    type: str
    conversation_id: str
    clarification: str | None = None
    missing_fields: list[str] | None = None
    itinerary: ItineraryOut | None = None
