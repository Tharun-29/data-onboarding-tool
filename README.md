# data-onboarding-tool

Customer data onboarding tool: upload a messy CSV/Excel file, map columns to a target schema, validate rows, and load clean data.

**Status:** Week 1. The API has a health check only. See the [design doc](docs/design.md) for what is planned.

## Run locally

Needs Python 3.13.

```bash
python3.13 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
uvicorn app.main:app --reload
```

- Health check: http://localhost:8000/health
- API docs: http://localhost:8000/docs

## Test

```bash
pytest
ruff check .
```

## Run in Docker

```bash
docker build -t data-onboarding-tool .
docker run --rm -p 8000:8000 data-onboarding-tool
```
