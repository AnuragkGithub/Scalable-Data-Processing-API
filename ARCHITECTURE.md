# Scalable Data Processing API — Architecture Overview

## Objective

The objective of this project is to process very large CSV datasets under restricted memory conditions and expose the processing through a scalable non-blocking backend API.

The system performs an INNER JOIN between:

- users.csv (~500MB)
- transactions.csv (~500MB)

under a simulated environment with only 256MB RAM.

---

# System Design Goals

The architecture focuses on:

- Memory efficiency
- Non-blocking backend execution
- Concurrent request handling
- Scalable processing
- Modular backend design
- Logging and observability

---

# High-Level Architecture

                ┌───────────────────┐
                │     Client/API    │
                └─────────┬─────────┘
                          │
                          ▼
                ┌───────────────────┐
                │      FastAPI      │
                └─────────┬─────────┘
                          │
          ┌───────────────┴───────────────┐
          │                               │
          ▼                               ▼

┌──────────────────┐         ┌────────────────────┐
│ BackgroundTasks  │         │   Celery + Redis   │
└─────────┬────────┘         └─────────┬──────────┘
          │                            │
          ▼                            ▼

                ┌───────────────────┐
                │ Join Processor    │
                └─────────┬─────────┘
                          │
          ┌───────────────┴───────────────┐
          ▼                               ▼

 ┌────────────────┐            ┌────────────────┐
 │ users.csv      │            │ transactions   │
 └────────────────┘            └────────────────┘

                          │
                          ▼

                ┌───────────────────┐
                │ result_<job>.csv  │
                └───────────────────┘

---

# Assignment 1 — Out-of-Core JOIN

## Problem

Traditional pandas.merge() loads complete datasets into RAM.

This violates the memory constraint because:

- users.csv ≈ 500MB
- transactions.csv ≈ 500MB

Total memory requirement exceeds 256MB.

---

# Solution Strategy

The project uses chunk-based streaming.

## Step 1 — Users Lookup Loading

users.csv is read in chunks using:

```python
pd.read_csv(chunksize=100000)