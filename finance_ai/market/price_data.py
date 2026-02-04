def get_stock_trends(ticker):
    import yfinance as yf

    stock = yf.Ticker(ticker)
    hist = stock.history(period="3mo")

    if hist.empty or "Close" not in hist:
        return {"error": "No price data"}

    return {
        "current_price": float(hist["Close"].iloc[-1]),
        "start_price": float(hist["Close"].iloc[0]),
        "pct_change": float(
            (hist["Close"].iloc[-1] - hist["Close"].iloc[0]) / hist["Close"].iloc[0]
        )
    }
