from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Customer Data Onboarding Tool", version="0.1.0")


class HealthResponse(BaseModel):
    status: str


@app.get("/health")
def health() -> HealthResponse:
    """Liveness check. Does not touch the database, so it stays fast and cheap."""
    return HealthResponse(status="ok")
