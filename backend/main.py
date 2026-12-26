import httpx
from fastapi import FastAPI, HTTPException
from backend.schemas import TripRequest, Itinerary
from backend.llm import generate_itinerary

app = FastAPI(title="AI Travel Planner")

def calculate_budget(itinerary: Itinerary, requested_budget: float):
    activities = round(sum(activity.estimated_cost for day in itinerary.days for activity in day.activities), 2)
    accommodation = itinerary.budget.accommodation
    food = itinerary.budget.food
    transport = itinerary.budget.transport
    total = round( accommodation+food+transport+activities, 2 )

    return {
        "accommodation": accommodation,
        "food": food,
        "transport": transport,
        "activities": activities,
        "total": total,
        "requested_budget": requested_budget,
        "remaining": round(requested_budget - total, 2),
        "within_budget": total <= requested_budget
    }


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.post("/api/itinerary")
def create_itinerary(request: TripRequest):
    try:
        itinerary, metrics = generate_itinerary(request)

    except httpx.TimeoutException:
        raise HTTPException(status_code=504, detail="AI generation timed out")

    except httpx.RequestError:
        raise HTTPException(status_code=503, detail="Could not connect to Ollama")

    except httpx.HTTPStatusError:
        raise HTTPException(status_code=502, detail="Ollama returned an error")

    except (ValueError, KeyError):
        raise HTTPException(status_code=502, detail="Invalid AI response")

    budget = calculate_budget(itinerary, request.budget)

    return { "itinerary": itinerary, "budget": budget, "metrics": metrics }