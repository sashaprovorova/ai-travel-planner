import httpx
from backend.prompts import build_prompt
from backend.schemas import TripRequest, Itinerary


OLLAMA_URL="http://localhost:11434/api/chat"
MODEL="qwen2.5:3b"


def generate_itinerary(request: TripRequest):
    payload = {
        "model": MODEL,
        "stream": False,
        "format": Itinerary.model_json_schema(),
        "messages": [
            {
                "role": "system",
                "content": "You are a personalized travel planning assistant."
            },
            {
                "role": "user",
                "content": build_prompt(request)
            }
        ],
        "options": {
            "temperature": 0.3,
            "num_predict": 3000,
            "num_ctx": 8192
        }
    }

    response = httpx.post(OLLAMA_URL, json=payload, timeout=240)
    response.raise_for_status()
    data = response.json()
    itinerary = Itinerary.model_validate_json(data["message"]["content"])
    actual_days = [day.day for day in itinerary.days]
    expected_days = list(range(1, request.days+1))

    if actual_days!=expected_days:
        raise ValueError("Incorrect number or order of itinerary days")

    input_tokens = data["prompt_eval_count"]
    output_tokens = data["eval_count"]

    metrics = {
        "model": MODEL,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "total_tokens": input_tokens+output_tokens,
        "duration_seconds": round(data["total_duration"]/1_000_000_000, 2)
    }

    return itinerary, metrics