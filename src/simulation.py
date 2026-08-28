import numpy as np


def monte_carlo_simulation(
    S0,
    mu,
    sigma,
    days=252,
    simulations=1000,
    seed=42
):

    np.random.seed(seed)

    dt = 1 / 252

    Z = np.random.normal(
        0,
        1,
        size=(days, simulations)
    )

    prices = np.zeros(
        (days + 1, simulations)
    )

    prices[0] = S0

    for t in range(
        1,
        days + 1
    ):

        prices[t] = (
            prices[t - 1]
            * np.exp(
                (mu - 0.5 * sigma**2)
                * dt
                + sigma
                * np.sqrt(dt)
                * Z[t - 1]
            )
        )

    return prices