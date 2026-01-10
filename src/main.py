from fastapi import FastAPI

from src.routers.tasks import api_router
from src.routers.ml import ml_routers

app = FastAPI()

app.include_router(api_router)
app.include_router(ml_routers)
