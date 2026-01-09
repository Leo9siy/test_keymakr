import pytest_asyncio
from httpx import AsyncClient, ASGITransport

from src.main import app


@pytest_asyncio.fixture(scope="function")
async def client():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        yield client


@pytest_asyncio.fixture
async def populate(client):
    await client.post("/tasks/", json={"title": "Test task1", "description": "Test description1"})
    await client.post("/tasks/", json={"title": "Test task2", "description": "Test description2"})
