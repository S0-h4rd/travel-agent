import pytest
from unittest.mock import patch, AsyncMock


@pytest.mark.asyncio
async def test_chat_returns_itinerary(client):
    with patch("app.routers.chat.build_travel_graph") as mock_graph:
        mock_graph.return_value.ainvoke = AsyncMock(return_value={
            "itinerary": {
                "title": "杭州3日游",
                "destination": "杭州",
                "days": [],
                "total_budget": 2000,
            }
        })
        response = await client.post("/api/v1/chat", json={"message": "我想去杭州玩3天"})
    assert response.status_code == 200
    data = response.json()
    assert data["type"] == "itinerary"
    assert data["itinerary"]["destination"] == "杭州"


@pytest.mark.asyncio
async def test_chat_returns_clarification(client):
    with patch("app.routers.chat.build_travel_graph") as mock_graph:
        mock_graph.return_value.ainvoke = AsyncMock(return_value={
            "clarification": "请问您的具体出行日期是哪几天？",
            "missing_fields": ["start_date", "end_date"],
        })
        response = await client.post("/api/v1/chat", json={"message": "我想去旅游"})
    assert response.status_code == 200
    data = response.json()
    assert data["type"] == "clarification"
    assert "clarification" in data
