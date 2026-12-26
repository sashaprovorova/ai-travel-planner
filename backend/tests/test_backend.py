import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError
from backend import main
from backend.schemas import TripRequest, Itinerary

client = TestClient(main.app)

@pytest.fixture
def sample_itinerary():
    return Itinerary(
        destination="Lisbon",
        summary="A short cultural trip",
        days=[
            {
                "day": 1,
                "title": "Explore Lisbon",
                "activities": [
                    {
                        "time": "Morning",
                        "name": "Museum",
                        "description": "Visit a museum",
                        "estimated_cost": 15
                    },
                    {
                        "time": "Afternoon",
                        "name": "City walk",
                        "description": "Explore the city",
                        "estimated_cost": 0
                    }
                ]
            }
        ],
        budget={ "accommodation": 100, "food": 50, "transport": 20 },
        tips=["Check opening hours"]
    )


def test_health():
    response = client.get("/api/health")
    assert response.status_code==200
    assert response.json()=={"status": "ok"}


def test_valid_request():
    request = TripRequest(destination="Lisbon", days=2, budget=300, travelers=1)
    assert request.days==2


def test_invalid_days():
    with pytest.raises(ValidationError):
        TripRequest(destination="Lisbon", days=0, budget=300, travelers=1)


def test_budget_calculation(sample_itinerary):
    result = main.calculate_budget(sample_itinerary, 300)
    assert result["total"]==185
    assert result["remaining"]==115
    assert result["within_budget"] is True


def test_over_budget(sample_itinerary):
    result = main.calculate_budget(sample_itinerary, 150)
    assert result["remaining"]==-35
    assert result["within_budget"] is False


def test_itinerary_endpoint(monkeypatch, sample_itinerary):
    monkeypatch.setattr(main, "generate_itinerary", lambda request: (sample_itinerary, {"model": "qwen2.5:3b"}))

    response = client.post("/api/itinerary", json={"destination": "Lisbon", "days": 1, "budget": 300, "travelers": 1})

    assert response.status_code==200
    assert response.json()["budget"]["total"]==185