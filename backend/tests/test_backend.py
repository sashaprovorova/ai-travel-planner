import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError
from backend import main
from backend.schemas import TripRequest, Itinerary
from backend.schemas import Budget
import httpx
from backend import llm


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
        essentials={
            "accommodation": "Consider a budget hotel near the city center.",
            "transport": "Use public transportation and walking.",
            "food": "Explore local cafes and affordable restaurants."
        },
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

def test_invalid_food_budget():

    with pytest.raises(ValidationError):
        Budget(accommodation=100, food=0, transport=20)

def test_retry_missing_accommodation(monkeypatch, sample_itinerary):

    first_day = sample_itinerary.days[0]

    valid_itinerary = sample_itinerary.model_copy(update={"days": [ first_day, first_day.model_copy(update={"day": 2})]})

    invalid_itinerary = valid_itinerary.model_copy(update={"budget": valid_itinerary.budget.model_copy(update={"accommodation": 0})})

    responses = iter([invalid_itinerary, valid_itinerary])

    def mock_post(url, **kwargs):
        itinerary = next(responses)

        return httpx.Response(
            200,
            request=httpx.Request("POST", url),
            json={
                "message": {
                    "content": itinerary.model_dump_json()
                },
                "prompt_eval_count": 10,
                "eval_count": 20,
                "total_duration": 1_000_000_000
            }
        )

    monkeypatch.setattr(llm.httpx, "post", mock_post)
    monkeypatch.setattr(llm, "log_usage", lambda *args: None)
    itinerary, metrics = llm.generate_itinerary(TripRequest(destination="Lisbon", days=2, budget=300, travelers=1))

    assert itinerary.budget.accommodation > 0
    assert metrics["attempts"] == 2
    assert metrics["total_tokens"] == 60