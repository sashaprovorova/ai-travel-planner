export type Currency = "EUR" | "USD" | "GBP" | "RUB";
export type Pace = "relaxed" | "balanced" | "packed";

export interface TripRequest {
  destination: string;
  days: number;
  budget: number;
  currency: Currency;
  travelers: number;
  pace: Pace;
  interests: string[];
}

export interface Activity {
  time: "Morning" | "Afternoon" | "Evening";
  name: string;
  description: string;
  estimated_cost: number;
}

export interface DayPlan {
  day: number;
  title: string;
  activities: Activity[];
}

export interface Budget {
  accommodation: number;
  food: number;
  transport: number;
}

export interface Itinerary {
  destination: string;
  summary: string;
  days: DayPlan[];
  budget: Budget;
  essentials?: TravelEssentials;
  tips: string[];
}

export interface BudgetSummary extends Budget {
  activities: number;
  total: number;
  requested_budget: number;
  remaining: number;
  within_budget: boolean;
}

export interface GenerationMetrics {
  model: string;
  input_tokens: number;
  output_tokens: number;
  total_tokens: number;
  duration_seconds: number;
}

export interface ItineraryResponse {
  itinerary: Itinerary;
  budget: BudgetSummary;
  metrics: GenerationMetrics;
}

export interface SavedTrip {
  id: string;
  createdAt: string;
  request: TripRequest;
  result: ItineraryResponse;
}

export interface TravelEssentials {
  accommodation: string;
  transport: string;
  food: string;
}
