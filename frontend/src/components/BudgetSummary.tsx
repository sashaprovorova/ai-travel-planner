import type { BudgetSummary as BudgetData, Currency } from "../types/itinerary";

interface BudgetSummaryProps {
  budget: BudgetData;
  currency: Currency;
}

const BudgetSummary = ({ budget, currency }: BudgetSummaryProps) => {
  const categories = [
    {
      name: "Accommodation",
      value: budget.accommodation,
      color: "#547b63",
    },
    {
      name: "Food",
      value: budget.food,
      color: "#a9bc89",
    },
    {
      name: "Transport",
      value: budget.transport,
      color: "#8da7b7",
    },
    {
      name: "Activities",
      value: budget.activities,
      color: "#dfad70",
    },
  ];

  const formatCost = (value: number) =>
    new Intl.NumberFormat("en", {
      style: "currency",
      currency,
    }).format(value);

  return (
    <section className="budget-card">
      <h3>Estimated budget</h3>

      <div className="budget-heading">
        <div>
          <span className="budget-total">{formatCost(budget.total)}</span>

          <p>of {formatCost(budget.requested_budget)} budget</p>
        </div>

        <span
          className={
            budget.within_budget
              ? "budget-status success"
              : "budget-status warning"
          }
        >
          {budget.within_budget
            ? `${formatCost(budget.remaining)} left`
            : `${formatCost(Math.abs(budget.remaining))} over budget`}
        </span>
      </div>

      <div className="budget-bar" aria-hidden="true">
        {categories.map((category) => (
          <div
            key={category.name}
            style={{
              backgroundColor: category.color,
              width: budget.total
                ? `${(category.value / budget.total) * 100}%`
                : "0%",
            }}
          />
        ))}
      </div>

      <div className="budget-categories">
        {categories.map((category) => (
          <div className="budget-category" key={category.name}>
            <span
              className="budget-dot"
              style={{ backgroundColor: category.color }}
            />

            <span>{category.name}</span>

            <strong>{formatCost(category.value)}</strong>
          </div>
        ))}
      </div>

      {!budget.within_budget && (
        <p className="budget-warning">
          Estimated costs exceed your budget. Consider adjusting your
          preferences or increasing your budget.
        </p>
      )}
    </section>
  );
};

export default BudgetSummary;
