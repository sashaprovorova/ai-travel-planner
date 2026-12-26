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
- Accommodation, food and transport are mandatory budget categories.
- Estimate accommodation for days minus one nights.
- Include the cost of daily meals for every traveler.
- Include realistic local transport expenses when needed.
- Never use zero to represent an unknown expense.
- Accommodation must be positive for trips longer than one day.
- If realistic costs exceed the requested budget, return the estimated expenses anyway.
- Never reduce expenses unrealistically just to fit the budget.
- Do not provide incomplete budget estimates.
- Do not calculate or state total trip costs or remaining budget in the summary or tips.
- The application calculates the total budget separately.
- Tips should focus on practical travel recommendations.
- For free public spaces, use zero activity cost unless there is a specific paid activity.
- Provide personalized accommodation recommendations, including suitable neighborhoods and accommodation types.
- Provide practical local transportation recommendations.
- Recommend local dining options, cuisines and affordable food choices.
- Ensure recommendations match the destination, budget and number of travelers.
- Do not invent hotel availability or claim that booking prices have been verified.
- Keep each travel essentials recommendation concise.
- All estimated costs must cover the entire group, not just one traveler.
- Prioritize affordable accommodation, public transportation and inexpensive dining when the budget is limited.
- Allocate the budget to essential expenses before selecting paid activities.
- Prefer free or low-cost attractions when the remaining budget is limited.
- Do not include personal shopping purchases in activity costs.
- Avoid luxury hotels, premium experiences and expensive restaurants unless the budget supports them.
""".strip()