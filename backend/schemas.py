from typing import Literal
from pydantic import BaseModel, Field


class TripRequest(BaseModel):
    destination: str = Field(min_length=2, max_length=100)
    days: int = Field(ge=1, le=7)
    budget: float = Field(ge=50, le=50000)
    currency: Literal["EUR", "USD", "GBP", "RUB"] = "EUR"
    travelers: int = Field(ge=1, le=8)
    pace: Literal["relaxed", "balanced", "packed"] = "balanced"
    interests: list[str] = Field(default_factory=list, max_length=8)


class Activity(BaseModel):
    time: Literal["Morning", "Afternoon", "Evening"]
    name: str
    description: str
    estimated_cost: float = Field(ge=0)


class DayPlan(BaseModel):
    day: int = Field(ge=1, le=7)
    title: str
    activities: list[Activity] = Field(min_length=2, max_length=4)


class Budget(BaseModel):
    accommodation: float = Field(ge=0)
    food: float = Field(gt=0)
    transport: float = Field(ge=0)

class TravelEssentials(BaseModel):
    accommodation: str = Field(min_length=10)
    transport: str = Field(min_length=10)
    food: str = Field(min_length=10)

class Itinerary(BaseModel):
    destination: str
    summary: str
    days: list[DayPlan] = Field(min_length=1, max_length=7)
    budget: Budget
    essentials: TravelEssentials
    tips: list[str] = Field(min_length=1, max_length=5)