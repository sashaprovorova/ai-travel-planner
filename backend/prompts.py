from backend.schemas import TripRequest

def build_prompt(request: TripRequest) -> str:
    interests = ", ".join(request.interests) or "general sightseeing"

    return f"""
Create a personalized travel itinerary using these preferences:

Destination: {request.destination}
Duration: {request.days} days
Total budget: {request.budget} {request.currency}
Travelers: {request.travelers}
Travel pace: {request.pace}
Interests: {interests}

Requirements:
- Generate exactly {request.days} consecutive days.
- Include 2-4 activities per day.
- Organize activities chronologically.
- Avoid repeating attractions.
- Adapt activities to the selected interests and travel pace.
- Provide estimated costs for the entire group of travelers.
- Activity costs should only include admission and activity fees.
- Estimate accommodation, food and local transport separately.
- Exclude transport to and from the destination.
- The total of accommodation, food, transport and all activity costs must fit within the requested budget if feasible.
- Do not count food or transport expenses again as activity costs.
- Prefer well-known, publicly accessible attractions.
- Avoid inventing attractions, businesses or exact admission prices.
- If the budget is insufficient, mention this in the tips.
- Do not claim that prices or opening hours have been verified.
- Keep descriptions concise.
- Return the response in English as valid JSON.
""".strip()