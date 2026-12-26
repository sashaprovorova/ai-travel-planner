import httpx
from backend.prompts import build_prompt
from backend.schemas import TripRequest, Itinerary
from backend.metrics import log_usage

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen2.5:3b"

def generate_itinerary(request: TripRequest):
    input_tokens = 0
    output_tokens = 0
    duration = 0
    validation_error = ""

    for attempt in range(2):
        prompt = build_prompt(request)

        if validation_error:
            prompt += (
                f"\nYour previous response was invalid: {validation_error}"
                "\nCorrect the problem and generate a complete itinerary."
            )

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
                    "content": prompt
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
        log_usage(data, MODEL, attempt + 1)
        input_tokens += data["prompt_eval_count"]
        output_tokens += data["eval_count"]
        duration += data["total_duration"]

        try:
            itinerary = Itinerary.model_validate_json(data["message"]["content"])
            actual_days = [day.day for day in itinerary.days]
            expected_days = list(range(1, request.days+1))

            if actual_days!=expected_days:
                raise ValueError("Incorrect itinerary days")

            if request.days>1 and itinerary.budget.accommodation<=0:
                raise ValueError("Accommodation costs must be included for overnight trips")

            return itinerary, {
                "model": MODEL,
                "input_tokens": input_tokens,
                "output_tokens": output_tokens,
                "total_tokens": input_tokens + output_tokens,
                "duration_seconds": round(duration / 1_000_000_000, 2),
                "attempts": attempt + 1
            }

        except ValueError as error:
            validation_error = str(error)[:500]

    raise ValueError(validation_error)