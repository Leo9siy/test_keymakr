from fastapi import Depends

from src.storage.service import TaskService
from src.storage.database import get_db

async def get_service(db: dict = Depends(get_db)):
    return TaskService(db)
