import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_signup(client: AsyncClient) -> None:
    response = await client.post("/auth/signup", json={})
    assert response.status_code == 200
    assert "message" in response.json()
    assert "signup" in response.json()["message"]


@pytest.mark.asyncio
async def test_login(client: AsyncClient) -> None:
    response = await client.post("/auth/login", json={})
    assert response.status_code == 200
    assert "message" in response.json()
    assert "login" in response.json()["message"]


@pytest.mark.asyncio
async def test_logout(client: AsyncClient) -> None:
    response = await client.post("/auth/logout")
    assert response.status_code == 200
    assert "message" in response.json()
    assert "logout" in response.json()["message"]


@pytest.mark.asyncio
async def test_me(client: AsyncClient) -> None:
    response = await client.get("/auth/me")
    assert response.status_code == 200
    assert "message" in response.json()
    assert "me" in response.json()["message"]
