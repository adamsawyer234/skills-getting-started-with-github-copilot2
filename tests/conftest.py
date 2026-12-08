import pytest
from fastapi.testclient import TestClient

from src.app import activities, app


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture
def test_activity(monkeypatch):
    activity_name = "Test Activity"
    activity = {
        "description": "Test activity description",
        "schedule": "Mondays at 3:00 PM",
        "max_participants": 5,
        "participants": ["existing@example.edu", "another@example.edu"],
    }
    monkeypatch.setitem(activities, activity_name, activity)
    return activity_name, activity
