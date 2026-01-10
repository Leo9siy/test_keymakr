from datetime import timedelta

from celery import Celery

app = Celery(
    "test_celery",
    backend="redis://redis:6379/0",
    broker="redis://redis:6379/0"
    # backend="redis://127.0.0.1:6379/0",
    # broker="redis://127.0.0.1:6379/0"
)

# celery -A src.celery_.main worker --loglevel=info --pool=solo


app.autodiscover_tasks(["src.scripts.scratch.main_script"])

app.conf.beat_schedule = {
    "fetch-every-5-seconds": {
        "task": "src.scripts.scratch.main_script.scratch_task",
        "schedule": timedelta(seconds=5)
    }
}
