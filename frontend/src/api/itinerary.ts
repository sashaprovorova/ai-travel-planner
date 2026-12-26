import type { TripRequest, ItineraryResponse } from "../types/itinerary";

export const generateItinerary = async (
  request: TripRequest,
): Promise<ItineraryResponse> => {
  const response = await fetch("/api/itinerary", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(request),
  });

  if (!response.ok) {
    const error = await response.json().catch(() => null);

    throw new Error(
      typeof error?.detail === "string"
        ? error.detail
        : "Failed to generate itinerary",
    );
  }

  return response.json();
};
