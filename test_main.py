from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_spec_v1_april():
    # Billing cycle: April 2026 (30 days)
    # old_price: 19, new_price: 59, days_remaining: 8
    # v1: (59 - 19) * (8 / 30) = 40 * 8 / 30 = 10.666666666666666
    payload = {
        "old_price": 19,
        "new_price": 59,
        "days_remaining": 8,
        "days_in_actual_month": 30,
        "spec": "v1"
    }
    response = client.post("/", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "charge" in data
    assert abs(data["charge"] - 10.666666666666666) < 0.001

def test_spec_v2_february_non_leap():
    # February (28 days)
    # v2: (59 - 19) * (6 / 28) = 40 * 6 / 28 = 8.571428571428571
    payload = {
        "old_price": 19,
        "new_price": 59,
        "days_remaining": 6,
        "days_in_actual_month": 28,
        "spec": "v2"
    }
    response = client.post("/", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "charge" in data
    assert abs(data["charge"] - 8.571428571428571) < 0.001

def test_spec_v1_february_non_leap():
    # February (28 days actual), but v1 uses 30
    # v1: (59 - 19) * (6 / 30) = 40 * 6 / 30 = 8.0
    payload = {
        "old_price": 19,
        "new_price": 59,
        "days_remaining": 6,
        "days_in_actual_month": 28,
        "spec": "v1"
    }
    response = client.post("/", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "charge" in data
    assert abs(data["charge"] - 8.0) < 0.001

def test_spec_v2_july_31_days():
    # July (31 days)
    # v2: (100 - 50) * (15 / 31) = 50 * 15 / 31 = 24.193548387096775
    payload = {
        "old_price": 50,
        "new_price": 100,
        "days_remaining": 15,
        "days_in_actual_month": 31,
        "spec": "v2"
    }
    response = client.post("/", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "charge" in data
    assert abs(data["charge"] - 24.193548387096775) < 0.001

def test_custom_endpoint_path():
    payload = {
        "old_price": 10,
        "new_price": 20,
        "days_remaining": 5,
        "days_in_actual_month": 30,
        "spec": "v1"
    }
    response = client.post("/prorate", json=payload)
    assert response.status_code == 200
    assert "charge" in response.json()

def test_invalid_spec():
    payload = {
        "old_price": 10,
        "new_price": 20,
        "days_remaining": 5,
        "days_in_actual_month": 30,
        "spec": "v3"
    }
    response = client.post("/", json=payload)
    assert response.status_code == 400
