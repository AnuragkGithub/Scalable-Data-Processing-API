# Scalable Data Processing API

Author: Anurag Karmakar

---

# Overview

This project implements a scalable backend system capable of processing very large CSV datasets under constrained memory conditions.

The system performs an INNER JOIN between two large datasets:

- users.csv (~500MB)
- transactions.csv (~500MB)

while simulating an execution environment restricted to 256MB RAM.

To satisfy the assignment constraints, the implementation avoids loading entire datasets into memory and instead uses chunk-based streaming and asynchronous backend processing.

The backend API is implemented using FastAPI and supports concurrent request handling through background task execution.

---

# Assignment Objectives

The assignment was divided into two parts:

## 1. Out-of-Core Data Join

Implemented features:
- Memory-efficient chunk processing
- Streaming INNER JOIN
- Incremental CSV writing
- Selective column loading
- Avoidance of full pandas.merge()

## 2. Non-Blocking API

Implemented features:
- FastAPI backend API
- Background asynchronous execution
- Concurrent request handling
- Structured logging
- Two execution approaches:
  - FastAPI BackgroundTasks
  - Celery + Redis

---

# Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend language |
| Pandas | Chunk-based CSV processing |
| FastAPI | REST API framework |
| Celery | Distributed task queue |
| Redis | Message broker |
| Logging | Monitoring and observability |

---

# Project Structure

```text
AnuragKarmakar_ScalableDataProcessingAPI/
│
├── app/
│   ├── main.py
│   ├── join_processor.py
│   ├── celery_worker.py
│   ├── logger_config.py
│   ├── config.py
│   └── duckdb_join.py
│
├── data/
├── logs/
├── screenshots/
├── generate_data.py
├── requirements.txt
├── README.md
├── ARCHITECTURE.md
└── .gitignore

How To Run The Project
Step 1 — Install Dependencies
pip install -r requirements.txt
Step 2 — Generate Synthetic Dataset
python generate_data.py

This creates:

users.csv
transactions.csv

inside the data folder.

Step 3 — Start FastAPI Server
uvicorn app.main:app --reload

The server starts at:

http://127.0.0.1:8000
Step 4 — Open Swagger Documentation

Open:

http://127.0.0.1:8000/docs

Swagger UI provides interactive API testing.

Step 5 — Trigger Background JOIN

Use endpoint:

POST /trigger-join/background

Expected response:

{
  "message": "Background join started",
  "job_id": "uuid",
  "approach": "FastAPI BackgroundTasks"
}
Step 6 — Verify Logs

Logs are generated inside:

logs/app.log

Example:

[job_id] JOIN OPERATION STARTED
[job_id] Loading users into memory-efficient lookup
[job_id] Processing transactions started
[job_id] JOIN OPERATION COMPLETED
Step 7 — Verify Generated Output

JOIN results are generated as:

data/result_<job_id>.csv

Each request creates a unique output file to support concurrent-safe execution.