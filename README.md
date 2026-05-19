# Scalable Data Processing API

## Overview
This project demonstrates:

1. Memory-efficient out-of-core INNER JOIN processing
2. Non-blocking FastAPI backend architecture
3. Background task execution
4. Production-grade scalable design

## Features
- Chunk-based CSV processing
- Low-memory streaming architecture
- FastAPI asynchronous API
- Background task execution
- Celery + Redis scalable worker support
- Structured logging
- Job tracking

---

## Project Structure

```
scalable_data_processing_api/
│
├── app/
│   ├── main.py
│   ├── join_processor.py
│   ├── celery_worker.py
│   ├── logger_config.py
│   └── config.py
│
├── data/
│   ├── users.csv
│   ├── transactions.csv
│   └── result.csv
│
├── logs/
│   └── app.log
│
├── generate_data.py
├── requirements.txt
└── README.md
```

---

## Installation

```bash
pip install -r requirements.txt
```

---

## Generate Dataset

```bash
python generate_data.py
```

---

## Run FastAPI Server

```bash
uvicorn app.main:app --reload
```

---

## Trigger Join API

```bash
POST /trigger-join/background
POST /trigger-join/celery
```

---

## Start Redis

```bash
redis-server
```

---

## Start Celery Worker

```bash
celery -A app.celery_worker worker --loglevel=info
```
