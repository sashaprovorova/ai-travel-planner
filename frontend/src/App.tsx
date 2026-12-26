import { useState } from "react";

import TripForm from "./components/TripForm";
import ItineraryView from "./components/Itinerary";
import BudgetSummary from "./components/BudgetSummary";
import GenerationMetrics from "./components/GenerationMetrics";
import SavedTrips from "./components/SavedTrips";

import { generateItinerary } from "./api/itinerary";
import { loadSavedTrips, storeSavedTrips } from "./utils/storage";

import type {
  TripRequest,
  ItineraryResponse,
  SavedTrip,
} from "./types/itinerary";

import "./App.scss";

const initialValues: TripRequest = {
  destination: "",
  days: 3,
  budget: 500,
  currency: "EUR",
  travelers: 1,
  pace: "balanced",
  interests: ["Culture", "Food"],
};

const App = () => {
  const [values, setValues] = useState<TripRequest>(initialValues);

  const [result, setResult] = useState<ItineraryResponse | null>(null);
  const [generatedRequest, setGeneratedRequest] = useState<TripRequest | null>(
    null,
  );

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const [savedTrips, setSavedTrips] = useState<SavedTrip[]>(loadSavedTrips);

  const [activeSavedId, setActiveSavedId] = useState<string | null>(null);

  const [message, setMessage] = useState("");

  const handleGenerate = async () => {
    setLoading(true);
    setError("");
    setMessage("");
    setResult(null);
    setActiveSavedId(null);

    try {
      const request = {
        ...values,
        destination: values.destination.trim(),
      };

      const response = await generateItinerary(request);

      setResult(response);
      setGeneratedRequest(request);
    } catch (error) {
      setError(error instanceof Error ? error.message : "Something went wrong");
    } finally {
      setLoading(false);
    }
  };

  const handleSave = () => {
    if (!result || !generatedRequest || activeSavedId) {
      return;
    }

    const trip: SavedTrip = {
      id: crypto.randomUUID(),
      createdAt: new Date().toISOString(),
      request: generatedRequest,
      result,
    };

    const updatedTrips = [trip, ...savedTrips];

    try {
      storeSavedTrips(updatedTrips);
      setSavedTrips(updatedTrips);
      setActiveSavedId(trip.id);
      setMessage("Trip saved successfully.");
    } catch {
      setMessage("Unable to save the trip in browser storage.");
    }
  };

  const handleOpen = (trip: SavedTrip) => {
    setValues(trip.request);
    setGeneratedRequest(trip.request);
    setResult(trip.result);
    setActiveSavedId(trip.id);
    setError("");
    setMessage("");
  };

  const handleDelete = (id: string) => {
    const updatedTrips = savedTrips.filter((trip) => trip.id !== id);

    try {
      storeSavedTrips(updatedTrips);
      setSavedTrips(updatedTrips);

      if (activeSavedId === id) {
        setActiveSavedId(null);
      }

      setMessage("Trip removed.");
    } catch {
      setMessage("Unable to remove the trip.");
    }
  };

  return (
    <>
      <header className="header">
        <h2>AI Travel Planner</h2>
      </header>

      <main className="container">
        <section className="hero">
          <h1>Where to next?</h1>
          <p>
            Discover a personalized travel itinerary based on your interests,
            budget and travel style.
          </p>
        </section>

        <div className="dashboard">
          <section className="panel">
            <TripForm
              values={values}
              loading={loading}
              onChange={setValues}
              onSubmit={handleGenerate}
            />
          </section>

          <section className="panel results">
            <h2>Your itinerary</h2>

            {loading && (
              <div className="empty-state" role="status">
                <h3>Planning your adventure...</h3>
                <p>This may take a few moments.</p>
              </div>
            )}

            {error && (
              <div className="error" role="alert">
                {error}
              </div>
            )}

            {!result && !loading && !error && (
              <div className="empty-state">
                <h3>Your next adventure awaits</h3>
                <p>
                  Fill in your preferences to generate a personalized travel
                  plan.
                </p>
              </div>
            )}

            {result && generatedRequest && (
              <>
                <ItineraryView
                  itinerary={result.itinerary}
                  request={generatedRequest}
                />

                <BudgetSummary
                  budget={result.budget}
                  currency={generatedRequest.currency}
                />

                <GenerationMetrics metrics={result.metrics} />

                <button
                  className="generate-button save-button"
                  onClick={handleSave}
                  disabled={Boolean(activeSavedId)}
                >
                  {activeSavedId ? "Trip saved" : "Save trip"}
                </button>
              </>
            )}

            {message && (
              <p className="status-message" role="status">
                {message}
              </p>
            )}
          </section>
        </div>

        <SavedTrips
          trips={savedTrips}
          loading={loading}
          onOpen={handleOpen}
          onDelete={handleDelete}
        />
      </main>
    </>
  );
};

export default App;
