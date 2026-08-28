import numpy as np


def calculate_log_returns(prices):
    return np.log(
        prices / prices.shift(1)
    )


def annualized_volatility(returns):
    return returns.std() * np.sqrt(252)