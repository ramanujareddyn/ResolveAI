
import pytest
from fastapi.testclient import TestClient
import backend.main

client = TestClient(backend.main.app)

def test_health_check():
    response = client.get("/api/v1/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

@pytest.mark.parametrize(
    "logs, expected_severity, expected_errors",
    [
        ("INFO Server started", "low", 0),
        ("WARNING High latency", "medium", 0),
        ("ERROR Database timeout", "high", 1),
        (
            "ERROR Payment failed\nCRITICAL Service unavailable",
            "critical",
            2
        ),
    ]
)
def test_incident_classification(
    logs, expected_severity, expected_errors
):
    response = client.post(
        "/api/v1/incidents",
        json={
            "service_name": "payment-service",
            "logs": logs
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["severity"] == expected_severity
    assert data["error_count"] == expected_errors
    assert data["incident_id"]

def test_invalid_request():
    response = client.post(
        "/api/v1/incidents",
        json={
            "service_name": "payment-service",
            "logs": ""
        }
    )

    assert response.status_code == 422