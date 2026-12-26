import json
from datetime import datetime, timezone
from pathlib import Path

LOG_FILE = Path("logs/ai_usage.jsonl")

def log_usage(data: dict, model: str, attempt: int):
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)

    input_tokens = data["prompt_eval_count"]
    output_tokens = data["eval_count"]

    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "model": model,
        "attempt": attempt,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "total_tokens": input_tokens + output_tokens,
        "duration_seconds": round(data["total_duration"]/1_000_000_000, 2)
    }

    with LOG_FILE.open("a", encoding="utf-8") as file:
        file.write(json.dumps(record)+"\n")


def show_metrics():
    if not LOG_FILE.exists():
        print("No AI usage recorded yet.")
        return

    with LOG_FILE.open(encoding="utf-8") as file:
        records = [json.loads(line) for line in file if line.strip()]

    if not records:
        print("No AI usage recorded yet.")
        return

    report = {
        "model_responses": len(records),
        "input_tokens": sum(
            item["input_tokens"] for item in records
        ),
        "output_tokens": sum(
            item["output_tokens"] for item in records
        ),
        "total_tokens": sum(
            item["total_tokens"] for item in records
        ),
        "average_duration_seconds": round(sum(item["duration_seconds"] for item in records)/len(records), 2)
    }

    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    show_metrics()