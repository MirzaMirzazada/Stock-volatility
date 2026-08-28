# Data

This directory is used for financial market data used in the volatility modeling project.

## Data Source

The S&P 500 historical market data is obtained using the `yfinance` Python library.

Ticker:

```text
^GSPC
```

The dataset contains daily market information including:

* Open price
* High price
* Low price
* Close price
* Trading volume

## Time Period

The analysis uses daily S&P 500 data from:

```text
2010-01-01
```

to:

```text
2026-01-01
```

## Data Processing

The raw market data is downloaded programmatically and processed in the main Jupyter notebook.

The analysis includes:

1. Removing missing observations
2. Extracting closing prices
3. Calculating logarithmic returns
4. Calculating historical volatility
5. Calculating rolling volatility
6. Preparing returns for GARCH modeling

## Reproducibility

The dataset does not need to be manually downloaded. It can be retrieved by running the data collection section of the notebook.

This approach keeps the repository lightweight and allows the analysis to be reproduced using the same data source.
