import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_approve_user(client: AsyncClient) -> None:
    response = await client.post("/admin/approve-user/some-uuid")
    assert response.status_code == 200
    assert "message" in response.json()
    assert "approve user" in response.json()["message"]


@pytest.mark.asyncio
async def test_seed_wordbank(client: AsyncClient) -> None:
    response = await client.post("/admin/wordbank/seed")
    assert response.status_code == 200
    assert "message" in response.json()
    assert "seed wordbank" in response.json()["message"]


@pytest.mark.asyncio
async def test_list_users(client: AsyncClient) -> None:
    response = await client.get("/admin/users")
    assert response.status_code == 200
    assert "message" in response.json()
    assert "list pending users" in response.json()["message"]
