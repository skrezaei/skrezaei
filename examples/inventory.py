"""Single-period inventory example with illustrative demand probabilities."""

DEMAND_PERCENT = {80: 15, 100: 45, 120: 30, 140: 10}


def expected_cost(stock: int, shortage: int = 4, surplus: int = 1) -> float:
    """Return the probability-weighted cost of unmet demand and leftover stock."""
    total = 0
    for demand, percent in DEMAND_PERCENT.items():
        missing = max(demand - stock, 0)
        leftover = max(stock - demand, 0)
        total += percent * (shortage * missing + surplus * leftover)
    return total / 100


if __name__ == "__main__":
    # Stock above peak demand only adds surplus cost.
    quantities = range(max(DEMAND_PERCENT) + 1)
    for penalty in (4, 1):
        costs = {q: expected_cost(q, shortage=penalty) for q in quantities}
        best = min(costs, key=costs.get)
        print(f"Shortage cost {penalty} | Stock {best} | Expected cost {costs[best]:.2f}")
