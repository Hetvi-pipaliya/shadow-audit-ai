from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/")
    assert response.status_code == 200

def test_normal_transaction_allow():
    payload = {
        "email": "hetvi.normal@example.com",
        "amount": 500.0,
        "currency": "INR",
        "timestamp": "2026-12-09T10:00:00Z"
    }
    response = client.post("/webhook/razorpay", json=payload)
    assert response.status_code == 200
    assert response.json().get("decision") == "ALLOW"

def test_fraud_burst_velocity():
    for i in range(6):
        payload = {
            "email": "attacker.burst@example.com",
            "amount": 25000.0,
            "currency": "INR",
            "timestamp": f"2026-12-09T10:00:0{i}Z"
        }
        response = client.post("/webhook/razorpay", json=payload)
    assert response.status_code == 200
    assert response.json().get("decision") in ["REVIEW", "BLOCK"]

def test_events_endpoint():
    response = client.get("/events")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_invalid_payload():
    response = client.post("/webhook/razorpay", json={"invalid_field": 123})
    assert response.status_code == 422
