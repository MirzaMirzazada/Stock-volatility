import numpy as np


def rolling_volatility(
    returns,
    window=30
):
    daily_volatility = (
        returns
        .rolling(window)
        .std()
    )

    annualized_volatility = (
        daily_volatility
        * np.sqrt(252)
    )

    return annualized_volatility
