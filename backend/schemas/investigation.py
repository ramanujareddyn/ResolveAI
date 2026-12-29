
from typing import Literal

from pydantic import BaseModel, Field, field_validator

class InvestigationRequest(BaseModel):
    service_name: str = Field(
        min_length=1,
        max_length=100
    )

    logs: str = Field(
        min_length=1,
        max_length=12000
    )

    @field_validator("service_name", "logs")
    @classmethod
    def reject_blank_input(cls, value: str):
        if not value.strip():
            raise ValueError("Input cannot be blank")

        return value

class InvestigationResult(BaseModel):
    summary: str

    suspected_root_cause: str

    evidence: list[str]

    confidence: Literal[
        "low", "medium", "high"
    ]

    recommended_actions: list[str]

    requires_more_evidence: bool

class InvestigationResponse(BaseModel):
    service_name: str
    model: str
    latency_ms: float
    input_tokens: int | None = None
    output_tokens: int | None = None
    investigation: InvestigationResult