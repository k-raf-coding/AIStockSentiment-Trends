from news.fetch_news import fetch_articles

articles = fetch_articles("economy")
print(f"Articles returned: {len(articles)}")

if articles:
    print("First title:", articles[0]["title"])

