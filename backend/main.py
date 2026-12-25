
from datetime import datetime, timezone
from typing import Literal
from uuid import uuid4

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(
    title="ResolveAI",
    description="AI-powered incident investigation platform",
    version="0.1.0"
)


class IncidentRequest(BaseModel):
    service_name: str = Field(min_length=1, max_length=100)
    logs: str = Field(min_length=1, max_length=50000)


class IncidentResponse(BaseModel):
    incident_id: str
    service_name: str
    severity: Literal["low", "medium", "high", "critical"]
    error_count: int
    status: str
    created_at: datetime


@app.get("/")
def root():
    return {
        "application": "ResolveAI",
        "version": "0.1.0",
        "message": "Incident investigation platform"
    }


@app.get("/api/v1/health")
def health_check():
    return {"status": "healthy"}


@app.post(
    "/api/v1/incidents",
    response_model=IncidentResponse,
    status_code=201
)
def create_incident(request: IncidentRequest):

    lines = request.logs.upper().splitlines()

    error_count = sum(
        "ERROR" in line or "CRITICAL" in line
        for line in lines
    )

    if any("CRITICAL" in line for line in lines):
        severity = "critical"
    elif error_count > 0:
        severity = "high"
    elif any("WARNING" in line for line in lines):
        severity = "medium"
    else:
        severity = "low"

    return IncidentResponse(
        incident_id=str(uuid4()),
        service_name=request.service_name,
        severity=severity,
        error_count=error_count,
        status="received",
        created_at=datetime.now(timezone.utc)
    )
