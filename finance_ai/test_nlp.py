from nlp.embeddings import embed_text
from nlp.sentiment import get_sentiment

text = """
everything is neutral nothing is changing, nothing is good or bad.
"""

embedding = embed_text(text)
sentiment = get_sentiment(text)

print("Embedding shape:", embedding.shape)
print("Sentiment:", sentiment)
