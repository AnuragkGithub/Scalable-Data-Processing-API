import uuid
from fastapi import FastAPI, BackgroundTasks
from app.join_processor import perform_join
from app.celery_worker import run_join_task

app = FastAPI(
    title="Scalable Data Processing API",
    version="1.0.0"
)


@app.get("/")
async def health_check():
    return {
        "status": "running"
    }


# ----------------------------------------
# APPROACH 1
# FastAPI BackgroundTasks
# ----------------------------------------

@app.post("/trigger-join/background")
async def trigger_background_join(
    background_tasks: BackgroundTasks
):

    job_id = str(uuid.uuid4())

    background_tasks.add_task(
    perform_join,
    job_id
    )

    return {
        "message": "Background join started",
        "job_id": job_id,
        "approach": "FastAPI BackgroundTasks"
    }


# ----------------------------------------
# APPROACH 2
# Celery + Redis
# ----------------------------------------

@app.post("/trigger-join/celery")
async def trigger_celery_join():

    task = run_join_task.delay()

    return {
        "message": "Celery join submitted",
        "job_id": task.id,
        "approach": "Celery + Redis"
    }
