# nlp/sentiment.py
from transformers import pipeline

sentiment_model = pipeline("sentiment-analysis")

def get_sentiment(text):
    result = sentiment_model(text[:512])[0]
    score = result["score"]
    return score if result["label"] == "POSITIVE" else -score
