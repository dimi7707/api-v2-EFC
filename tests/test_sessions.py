import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_get_next_session(client: AsyncClient) -> None:
    response = await client.get("/sessions/next")
    assert response.status_code == 200
    assert "message" in response.json()
    assert "get next session" in response.json()["message"]


@pytest.mark.asyncio
async def test_start_session(client: AsyncClient) -> None:
    response = await client.post("/sessions", json={})
    assert response.status_code == 200
    assert "message" in response.json()
    assert "start session" in response.json()["message"]


@pytest.mark.asyncio
async def test_submit_activity(client: AsyncClient) -> None:
    response = await client.post("/sessions/test-id/activity", json={})
    assert response.status_code == 200
    assert "message" in response.json()
    assert "submit activity" in response.json()["message"]


@pytest.mark.asyncio
async def test_get_session_results(client: AsyncClient) -> None:
    response = await client.get("/sessions/test-id/results")
    assert response.status_code == 200
    assert "message" in response.json()
    assert "session results" in response.json()["message"]
