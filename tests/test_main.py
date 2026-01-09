import pytest


@pytest.mark.asyncio
async def test_create_task(client):
    response = await client.post("/tasks/", json={"title": "Test task", "description": "Test description"})
    assert response.status_code == 201
    assert response.json() == {"id": 1, "title": "Test task", "description": "Test description", "done": False}


@pytest.mark.asyncio
async def test_get_tasks(client, populate):
    response = await client.get("/tasks/")
    assert response.status_code == 200
    assert isinstance(response.json()["tasks"], list)
    assert len(response.json()["tasks"]) == 2


@pytest.mark.asyncio
async def test_update_task(client):
    task = {"title": "Updated task", "description": "Updated description"}
    response = await client.put("/tasks/1/", json=task)
    assert response.status_code == 200
    assert response.json() == {"detail": "Task updated"}


@pytest.mark.asyncio
async def test_delete_task(client):
    await client.post("/tasks/", json={"title": "Test task", "description": "Test description"})

    response = await client.delete("/tasks/1/")
    assert response.status_code == 200
    assert response.json() == {"detail": "Task deleted successfully"}