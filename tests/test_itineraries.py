import pytest


@pytest.mark.asyncio
async def test_list_itineraries_empty(client):
    response = await client.get("/api/v1/itineraries", params={"conversation_id": "00000000-0000-0000-0000-000000000000"})
    assert response.status_code == 200
    assert response.json() == []


@pytest.mark.asyncio
async def test_list_itineraries_requires_conversation_id(client):
    response = await client.get("/api/v1/itineraries")
    assert response.status_code == 422
