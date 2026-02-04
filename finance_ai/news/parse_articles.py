# news/parse_articles.py
from newspaper import Article
import time

def download_full_text(article_meta):
    article = Article(article_meta["url"])
    article.download()
    time.sleep(0.5)
    article.parse()

    return {
        "title": article_meta["title"],
        "source": article_meta["source"]["name"],
        "published_at": article_meta["publishedAt"],
        "text": article.text
    }
