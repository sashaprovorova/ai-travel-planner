import type { FormEvent } from "react";
import type { Currency, Pace, TripRequest } from "../types/itinerary";

interface TripFormProps {
  values: TripRequest;
  loading: boolean;
  onChange: (values: TripRequest) => void;
  onSubmit: () => void;
}

const interests = [
  "Culture",
  "Food",
  "Sightseeing",
  "Nature",
  "Museums",
  "Shopping",
  "Nightlife",
  "Hidden gems",
];

const TripForm = ({ values, loading, onChange, onSubmit }: TripFormProps) => {
  const update = (patch: Partial<TripRequest>) => {
    onChange({ ...values, ...patch });
  };

  const toggleInterest = (interest: string) => {
    update({
      interests: values.interests.includes(interest)
        ? values.interests.filter((item) => item !== interest)
        : [...values.interests, interest],
    });
  };

  const handleSubmit = (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    onSubmit();
  };

  return (
    <form className="trip-form" onSubmit={handleSubmit}>
      <h2>Plan your trip</h2>

      <fieldset disabled={loading}>
        <label>
          Destination
          <input
            required
            minLength={2}
            maxLength={100}
            placeholder="e.g. Lisbon, Portugal"
            value={values.destination}
            onChange={(event) => update({ destination: event.target.value })}
          />
        </label>

        <div className="form-row">
          <label>
            Days
            <input
              type="number"
              min={1}
              max={7}
              required
              value={values.days || ""}
              onChange={(event) => update({ days: Number(event.target.value) })}
            />
          </label>

          <label>
            Travelers
            <input
              type="number"
              min={1}
              max={8}
              required
              value={values.travelers || ""}
              onChange={(event) =>
                update({ travelers: Number(event.target.value) })
              }
            />
          </label>
        </div>

        <div className="form-row">
          <label>
            Budget
            <input
              type="number"
              min={50}
              max={50000}
              required
              value={values.budget || ""}
              onChange={(event) =>
                update({ budget: Number(event.target.value) })
              }
            />
          </label>

          <label>
            Currency
            <select
              value={values.currency}
              onChange={(event) =>
                update({ currency: event.target.value as Currency })
              }
            >
              <option value="EUR">EUR</option>
              <option value="USD">USD</option>
              <option value="GBP">GBP</option>
              <option value="RUB">RUB</option>
            </select>
          </label>
        </div>

        <p className="field-note">
          Total budget for all travelers, excluding travel to the destination.
        </p>

        <label>
          Travel pace
          <select
            value={values.pace}
            onChange={(event) => update({ pace: event.target.value as Pace })}
          >
            <option value="relaxed">Relaxed</option>
            <option value="balanced">Balanced</option>
            <option value="packed">Packed</option>
          </select>
        </label>

        <div className="interests">
          <p>Interests</p>

          <div className="chips">
            {interests.map((interest) => (
              <button
                type="button"
                key={interest}
                aria-pressed={values.interests.includes(interest)}
                className={
                  values.interests.includes(interest) ? "chip active" : "chip"
                }
                onClick={() => toggleInterest(interest)}
              >
                {interest}
              </button>
            ))}
          </div>
        </div>

        <button className="generate-button" type="submit">
          {loading ? "Generating your itinerary..." : "Generate itinerary"}
        </button>
      </fieldset>
    </form>
  );
};

export default TripForm;
