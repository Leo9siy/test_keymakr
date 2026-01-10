from typing import Annotated

from fastapi import APIRouter, Depends

from src.depencies import get_service
from src.schemas.tasks import TaskCreateSchema
from src.storage.service import TaskService


api_router = APIRouter()
service_dep = Annotated[TaskService, Depends(get_service)]


@api_router.get(
    path="/tasks/",
    status_code=200
)
async def get_tasks(
    service: service_dep,
):
    return await service.get_tasks()


@api_router.post(
    path="/tasks/",
    status_code=201
)
async def create_task(
    service: service_dep,
    data: TaskCreateSchema
):
    return await service.add_task(data)


@api_router.put(
    path="/tasks/{task_id}/",
    status_code=200
)
async def update_task(
    service: service_dep,
    data: TaskCreateSchema,
    task_id: int
):
    return await service.update_task(task_id, data)


@api_router.delete(
    path="/tasks/{task_id}/",
    status_code=200
)
async def delete_task(
    service: service_dep,
    task_id: int
):
    return await service.delete_task(task_id)
