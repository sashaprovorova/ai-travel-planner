import type { Itinerary, TripRequest } from "../types/itinerary";

interface ItineraryProps {
  itinerary: Itinerary;
  request: TripRequest;
}

const ItineraryView = ({ itinerary, request }: ItineraryProps) => {
  const formatCost = (value: number) =>
    new Intl.NumberFormat("en", {
      style: "currency",
      currency: request.currency,
    }).format(value);

  return (
    <div className="itinerary">
      <div className="trip-heading">
        <h2>{itinerary.destination}</h2>

        <p>
          {request.days} days · {request.travelers} traveler(s) · {request.pace}{" "}
          pace
        </p>
      </div>
      {itinerary.essentials && (
        <section className="travel-essentials">
          <h3>Travel essentials</h3>

          <div className="essential-card">
            <h4>Accommodation</h4>
            <p>{itinerary.essentials.accommodation}</p>
          </div>

          <div className="essential-card">
            <h4>Local transportation</h4>
            <p>{itinerary.essentials.transport}</p>
          </div>

          <div className="essential-card">
            <h4>Food and dining</h4>
            <p>{itinerary.essentials.food}</p>
          </div>
        </section>
      )}
      {itinerary.days.map((day) => (
        <article className="day-card" key={day.day}>
          <div className="day-heading">
            <span className="day-number">
              {String(day.day).padStart(2, "0")}
            </span>

            <h3>{day.title}</h3>
          </div>

          {day.activities.map((activity, index) => (
            <div className="activity" key={index}>
              <span className="activity-time">{activity.time}</span>

              <div className="activity-description">
                <h4>{activity.name}</h4>
                <p>{activity.description}</p>
              </div>

              <span className="activity-cost">
                {formatCost(activity.estimated_cost)}
              </span>
            </div>
          ))}
        </article>
      ))}

      <div className="travel-tips">
        <h3>Travel tips</h3>

        <ul>
          {itinerary.tips.map((tip, index) => (
            <li key={index}>{tip}</li>
          ))}
        </ul>
      </div>

      <p className="disclaimer">
        AI-generated suggestions and estimated prices. Verify attractions,
        opening hours, availability and prices before traveling.
      </p>
    </div>
  );
};

export default ItineraryView;
