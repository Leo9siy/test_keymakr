from fastapi import HTTPException

from src.schemas.tasks import TaskCreateSchema, TaskDetailSchema, TaskListSchema, TaskResponseSchema
from src.storage.models import Task


class TaskService:
    def __init__(self, tasks: dict):
        self.tasks = tasks

    async def get_tasks(self):
        list_tasks = [
            TaskDetailSchema(
                title=task.title,
                description=task.description,
                done=task.done,
                id=id_
            ) for id_, task in self.tasks.items()
        ]

        return TaskListSchema(tasks=list_tasks)


    async def add_task(self, data: TaskCreateSchema):
        new_task = Task(
            title=data.title,
            description=data.description
        )
        task_id = len(self.tasks) + 1

        self.tasks[task_id] = new_task

        return TaskResponseSchema(
            title=data.title,
            description=data.description,
            done=data.done,
            id=task_id
        )


    async def update_task(self, task_id, data: TaskCreateSchema):
        task = self.tasks.get(task_id)

        if not task:
            raise HTTPException(
                status_code=404,
                detail="Task not found"
            )

        task.description = data.description
        return {"detail": "Task updated"}


    async def delete_task(self, task_id):
        task = self.tasks[task_id]
        if not task:
            raise HTTPException(
                status_code=404,
                detail="Task not found"
            )

        del self.tasks[task_id]

        return {"detail": "Task deleted successfully"}
