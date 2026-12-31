# ResolveAI

**AI-powered incident investigation using a local LLM**

ResolveAI is a development-stage incident investigation platform. It accepts application logs, classifies incident severity, and uses a locally hosted model to generate a structured investigation with suspected causes, supporting evidence, and suggested diagnostic actions.

> Status: active prototype. It assists engineering investigation; it does not autonomously resolve incidents or prove a root cause.

## Architecture

```mermaid
flowchart LR
    A[Service name and logs] --> B[FastAPI]
    B --> C[Incident severity rules]
    B --> D[Ollama local LLM]
    D --> E[Pydantic JSON validation]
    E --> F[Evidence verification against logs]
    F --> G[Structured investigation response]
```

## What is implemented

- Incident intake with deterministic severity classification and error counts.
- Local Ollama inference using a configurable model (default: `qwen3:1.7b`).
- Schema-validated summaries, suspected root causes, confidence, and recommended actions.
- Exact-substring evidence validation; unsupported evidence is rejected.
- Explicit timeout, unavailable-model, invalid-output, and server error handling.
- Inference latency and model token-count reporting.

## Tech stack

Python · FastAPI · Pydantic · Ollama · HTTPX · Uvicorn

## Getting started

Prerequisites: Python, Ollama running locally, and a supported local model. Run commands from the repository root in a virtual environment.

```bash
git clone https://github.com/ramanujareddyn/ResolveAI.git
cd ResolveAI
python -m venv .venv
# Activate the virtual environment for your operating system.
python -m pip install -r requirements.txt
python -m pip install fastapi python-dotenv
ollama pull qwen3:1.7b
python -m uvicorn backend.main:app --reload
```

The extra installation command covers imports used by the current backend but not listed in the checked-in dependency snapshot. Dependency compatibility and these instructions have not been execution-tested during this documentation update. If Ollama is not running, start it before calling the investigation endpoint.

API documentation: http://127.0.0.1:8000/docs

## API reference

| Method | Endpoint | Purpose |
| --- | --- | --- |
| GET | `/` | Service information |
| GET | `/api/v1/health` | Health check |
| POST | `/api/v1/incidents` | Classify and register an incident |
| POST | `/api/v1/investigate` | Generate a structured local-model investigation |

Example investigation request body:

```json
{
  "service_name": "checkout-service",
  "logs": "ERROR Database connection timed out"
}
```

Send this JSON to `POST /api/v1/investigate` using the interactive API documentation. The response includes the model, latency, token counts when available, and an investigation containing summary, suspected root cause, evidence, confidence, actions and an insufficient-evidence flag.

## Configuration

These values are read from environment variables in `backend/core/config.py`:

| Variable | Default |
| --- | --- |
| OLLAMA_HOST | http://127.0.0.1:11434 |
| OLLAMA_MODEL | qwen3:1.7b |
| LLM_TEMPERATURE | 0.1 |
| LLM_TIMEOUT | 180 seconds |
| LLM_MAX_TOKENS | 512 |
| LLM_CONTEXT_LENGTH | 4096 |

## Repository layout

```text
backend/
  main.py                 # FastAPI routes and HTTP error handling
  core/config.py          # Model serving configuration
  schemas/investigation.py # Request and response schemas
  services/llm_service.py # Ollama call and evidence validation
experiments/             # Engineering experiments
tests/                   # Test code
data/                    # Project data directory
```

## Engineering notes

The system treats logs as untrusted data, but prompt instructions alone are not a complete security boundary. Review logs for sensitive data, validate evidence, benchmark inference on intended hardware, and require human review before taking operational action. A model-generated suspected cause is not a verified incident diagnosis.

**Next steps:** expand evaluation cases, benchmark local inference, make dependencies reproducible, and build retrieval-backed incident context.
