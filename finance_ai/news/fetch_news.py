# news/fetch_news.py
import requests
from config import NEWS_API_KEY, REPUTABLE_SOURCES

def fetch_articles(query, from_date=None):
    sources = ",".join(REPUTABLE_SOURCES)

    url = "https://newsapi.org/v2/everything"
    params = {
        "q": query,
        "sources": sources,
        "apiKey": NEWS_API_KEY,
        "language": "en",
        "sortBy": "publishedAt"
    }

    if from_date:
        params["from"] = from_date

    response = requests.get(url, params=params)
    response.raise_for_status()
    return response.json()["articles"]