from typing import List

from pydantic import BaseModel


class TaskCreateSchema(BaseModel):
    title: str
    description: str
    done: bool = False



class TaskResponseSchema(TaskCreateSchema):
    id: int

    model_config = {"from_attributes": True}


class TaskDetailSchema(TaskResponseSchema):
    pass


class TaskListSchema(BaseModel):
    tasks: List[TaskDetailSchema]

