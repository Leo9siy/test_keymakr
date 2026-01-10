import joblib
from fastapi import APIRouter

from src.schemas.ml import TaskRequest

ml_routers = APIRouter()
model = joblib.load("src/scripts/ml/task_priority_model.joblib")

@ml_routers.post(
    path="/predict/",
    status_code=200
)
async def predict_priority(task: TaskRequest):
    description = task.task_description
    prediction = model.predict([description])[0]
    return {
        "task_description": description,
        "predicted_priority": prediction
    }
