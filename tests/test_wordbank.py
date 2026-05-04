import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_get_wordbank(client: AsyncClient) -> None:
    response = await client.get("/wordbank")
    assert response.status_code == 200
    assert "message" in response.json()
    assert "get wordbank" in response.json()["message"]


@pytest.mark.asyncio
async def test_get_word_detail(client: AsyncClient) -> None:
    response = await client.get("/wordbank/some-uuid")
    assert response.status_code == 200
    assert "message" in response.json()
    assert "get word detail" in response.json()["message"]
