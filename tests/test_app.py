from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_create_event_and_metrics() -> None:
    create_response = client.post(
        "/events",
        json={"customer_id": "cust-1", "event_type": "purchase", "amount": 40.5},
    )
    assert create_response.status_code == 200

    metrics_response = client.get("/customers/cust-1/metrics")
    assert metrics_response.status_code == 200
    assert metrics_response.json()["events"] >= 1


def test_cohorts() -> None:
    response = client.get("/analytics/cohorts")
    assert response.status_code == 200
