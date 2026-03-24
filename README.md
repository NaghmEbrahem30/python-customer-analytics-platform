# Python Customer Analytics Platform

FastAPI + PostgreSQL analytics backend for event ingestion, customer metrics, and cohort summaries.

## Core Capabilities

- Store customer events in PostgreSQL
- Aggregate KPIs by customer
- Cohort and retention-style summary endpoint
- SQLAlchemy ORM + Pydantic models
- Docker, tests, and CI

## API Endpoints

- `POST /events`
- `GET /customers/{customer_id}/metrics`
- `GET /analytics/cohorts`

## Run with Docker

```bash
docker compose up --build
```

## Test

```bash
pytest -q
```
