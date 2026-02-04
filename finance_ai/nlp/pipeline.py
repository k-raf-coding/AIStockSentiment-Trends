import statistics
from news.fetch_news import fetch_articles
from nlp.sentiment import get_sentiment
from market.price_data import get_stock_trends


def analyze_stock(query: str, ticker: str):
    # Fetch data
    articles = fetch_articles(query)
    price_data = get_stock_trends(ticker)

    # Error handling
    if not articles:
        return {"error": "No news data found"}

    if not price_data or "error" in price_data:
        return {"error": "No price data found (check ticker symbol)"}

    # Sentiment analysis
    scores = [get_sentiment(a["title"]) for a in articles]

    avg_sentiment = sum(scores) / len(scores)
    uncertainty = statistics.pstdev(scores) if len(scores) > 1 else 0.0

    # Price movement
    pct = price_data["pct_change"]

    # Derive trend from pct_change  ✅ OPTION 1
    price_trend = (
        "up" if pct > 0
        else "down" if pct < 0
        else "flat"
    )

    return {
        "company_query": query,
        "ticker": ticker,
        "news_sentiment": avg_sentiment,
        "sentiment_uncertainty": uncertainty,
        "current_price": price_data["current_price"],
        "price_change_pct": pct,
        "price_trend": price_trend,
        "articles_analyzed": len(scores)
    }

