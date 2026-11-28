
import pytest

from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_home(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"CloudFlow" in response.data


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "healthy"


def test_api_status(client):
    response = client.get("/api/status")
    assert response.status_code == 200

    data = response.get_json()

    assert data["service"] == "cloudflow-devops"
    assert data["status"] == "running"
    assert data["version"] == "3.0.0"


def test_metrics(client):
    client.get("/health")
    response = client.get("/metrics")

    assert response.status_code == 200
    assert b"cloudflow_http_requests_total" in response.data
    assert b"cloudflow_http_request_duration_seconds" in response.data


def test_not_found(client):
    response = client.get("/nonexistent")
    assert response.status_code == 404


def test_error_disabled(client, monkeypatch):
    monkeypatch.delenv("ENABLE_TEST_ERRORS", raising=False)

    response = client.get("/api/error")

    assert response.status_code == 404


def test_controlled_error(client, monkeypatch):
    monkeypatch.setenv("ENABLE_TEST_ERRORS", "1")

    response = client.get("/api/error")

    assert response.status_code == 500
    assert response.get_json()["error"] == "Controlled test error"
