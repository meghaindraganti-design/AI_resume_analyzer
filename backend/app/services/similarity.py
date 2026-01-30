from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def semantic_similarity(resume_text: str, job_text: str) -> float:
    v = TfidfVectorizer(stop_words="english", max_features=5000, ngram_range=(1, 2))
    X = v.fit_transform([resume_text, job_text])
    sim = cosine_similarity(X[0:1], X[1:2])[0][0]
    if sim < 0:
        sim = 0.0
    if sim > 1:
        sim = 1.0
    return float(sim)
