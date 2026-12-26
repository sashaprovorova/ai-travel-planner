import type { SavedTrip } from "../types/itinerary";

const STORAGE_KEY = "ai-travel-planner-trips";

export const loadSavedTrips = (): SavedTrip[] => {
  try {
    const data = localStorage.getItem(STORAGE_KEY);

    if (!data) {
      return [];
    }

    const trips = JSON.parse(data);

    return Array.isArray(trips) ? trips : [];
  } catch {
    return [];
  }
};

export const storeSavedTrips = (trips: SavedTrip[]) => {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(trips));
};
