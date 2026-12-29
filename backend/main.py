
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

import logging

import httpx

from fastapi import HTTPException
from ollama import ResponseError
from pydantic import ValidationError

from backend.schemas.investigation import (
    InvestigationRequest,
    InvestigationResponse
)

from backend.services.llm_service import (
    investigate_incident
)

logger = logging.getLogger(__name__)

@app.post(
    "/api/v1/investigate",
    response_model=InvestigationResponse
)
async def investigate(
    request: InvestigationRequest
):
    try:
        return await investigate_incident(request)

    except httpx.TimeoutException:
        raise HTTPException(
            status_code=504,
            detail="Model inference timed out"
        )

    except (httpx.RequestError, ConnectionError):
        raise HTTPException(
            status_code=503,
            detail="Model server is unavailable"
        )

    except ResponseError:
        raise HTTPException(
            status_code=502,
            detail="Model server returned an error"
        )

    except (ValidationError, ValueError):
        raise HTTPException(
            status_code=502,
            detail="Invalid or unsupported model output"
        )

    except Exception:
        logger.error("Unexpected investigation failure")

        raise HTTPException(
            status_code=500,
            detail="Investigation failed"
        )