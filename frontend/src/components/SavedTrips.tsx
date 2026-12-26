import type { SavedTrip } from "../types/itinerary";

interface SavedTripsProps {
  trips: SavedTrip[];
  loading: boolean;
  onOpen: (trip: SavedTrip) => void;
  onDelete: (id: string) => void;
}

const SavedTrips = ({ trips, loading, onOpen, onDelete }: SavedTripsProps) => {
  return (
    <section className="panel saved-trips">
      <h2>Saved trips ({trips.length})</h2>

      {trips.length === 0 && (
        <p className="field-note">
          Save your generated itineraries to access them later.
        </p>
      )}

      <div className="saved-trips-grid">
        {trips.map((trip) => (
          <article className="saved-trip-card" key={trip.id}>
            <h3>{trip.request.destination}</h3>

            <p>
              {trip.request.days} days · {trip.result.budget.total.toFixed(2)}{" "}
              {trip.request.currency}
            </p>

            <div className="saved-trip-actions">
              <button disabled={loading} onClick={() => onOpen(trip)}>
                Open trip
              </button>

              <button
                className="delete-button"
                onClick={() => onDelete(trip.id)}
              >
                Remove
              </button>
            </div>
          </article>
        ))}
      </div>
    </section>
  );
};

export default SavedTrips;
