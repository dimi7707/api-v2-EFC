import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_generate_exercise(client: AsyncClient) -> None:
    response = await client.post("/exercises/generate", json={})
    assert response.status_code == 200
    assert "message" in response.json()
    assert "generate exercise" in response.json()["message"]
