import sys
import os
import pytest
from fastapi.testclient import TestClient

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '.')))

from app.main import app

client = TestClient(app)

def test_weekend_fraud_detection():
    """
    Test Case: Submit a meal expense on a Sunday.
    Objective: Verify API-to-Engine integration and composite risk scoring.
    """
    test_data = {
        "user_id": 1021,
        "date": "2026-04-12T13:00:00",
        "amount": 1200.50,
        "merchant": "Burger King",
        "category": "Meals"
    }

    response = client.post("/ingest", json=test_data)
    
    assert response.status_code == 200
    result = response.json()
    
    assert result["risk_score"] == 75
    assert "Weekend Policy Violation" in result["flags_triggered"]
    assert result["review_required"] is True 

def test_safe_transaction_regression():
    """
    Test Case: Submit a standard weekday transaction.
    Objective: Ensure clean transactions do not trigger false positives.
    """
    test_data = {
        "user_id": 1021,
        "date": "2026-04-14T10:00:00",
        "amount": 45.00,
        "merchant": "Stationary Mart",
        "category": "Supplies"
    }

    response = client.post("/ingest", json=test_data)
    
    assert response.status_code == 200
    result = response.json()
    
    assert result["risk_score"] == 0
    assert len(result["flags_triggered"]) == 0
    assert result["review_required"] is False