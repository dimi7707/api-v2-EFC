import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_get_progress(client: AsyncClient) -> None:
    response = await client.get("/user/progress")
    assert response.status_code == 200
    assert "message" in response.json()
    assert "user progress dashboard" in response.json()["message"]


@pytest.mark.asyncio
async def test_get_stats(client: AsyncClient) -> None:
    response = await client.get("/user/stats")
    assert response.status_code == 200
    assert "message" in response.json()
    assert "user stats" in response.json()["message"]


@pytest.mark.asyncio
async def test_get_cohorts(client: AsyncClient) -> None:
    response = await client.get("/user/cohorts")
    assert response.status_code == 200
    assert "message" in response.json()
    assert "user cohorts" in response.json()["message"]
