# config.py

NEWS_API_KEY = "80d911ae2e724529915cc966ee9d8b1f"

REPUTABLE_SOURCES = [
    "bloomberg",
    "financial-times",
    "reuters",
    "the-wall-street-journal",
    "forbes"
]

BUY_THRESHOLD = 0.03
SELL_THRESHOLD = -0.03
UNCERTAINTY_LIMIT = 0.05

EMBEDDING_MODEL = "sentence-transformers/all-mpnet-base-v2"
