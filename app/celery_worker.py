from celery import Celery
from app.join_processor import perform_join

celery = Celery(
    "join_tasks",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0"
)


@celery.task(bind=True)
def run_join_task(self):

    perform_join()

    return {
        "status": "completed",
        "task_id": self.request.id
    }
