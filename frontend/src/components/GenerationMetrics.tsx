import type { GenerationMetrics as MetricsData } from "../types/itinerary";

interface GenerationMetricsProps {
  metrics: MetricsData;
}

const GenerationMetrics = ({ metrics }: GenerationMetricsProps) => {
  return (
    <section className="metrics-card">
      <h3>AI generation metrics</h3>

      <p className="model-name">{metrics.model}</p>

      <div className="metrics-grid">
        <div>
          <strong>{metrics.input_tokens}</strong>
          <span>Input tokens</span>
        </div>

        <div>
          <strong>{metrics.output_tokens}</strong>
          <span>Output tokens</span>
        </div>

        <div>
          <strong>{metrics.total_tokens}</strong>
          <span>Total tokens</span>
        </div>

        <div>
          <strong>{metrics.duration_seconds}s</strong>
          <span>Generation time</span>
        </div>
      </div>
    </section>
  );
};

export default GenerationMetrics;
