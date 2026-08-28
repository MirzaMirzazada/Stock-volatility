import yfinance as yf


def download_data(
    ticker="^GSPC",
    start="2010-01-01",
    end="2026-01-01"
):
    data = yf.download(
        ticker,
        start=start,
        end=end,
        auto_adjust=True
    )

    return data.dropna()