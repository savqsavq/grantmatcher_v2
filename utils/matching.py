import pandas as pd
import numpy as np
from difflib import SequenceMatcher
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def text_similarity(a, b):
    return SequenceMatcher(None, a.lower(), b.lower()).ratio()

def match_by_focus(df, focus, threshold=0.4):
    rows = []
    for _, r in df.iterrows():
        score = text_similarity(focus, r.focus)
        if score >= threshold:
            rows.append((r.program, r.focus, round(score, 2)))
    return pd.DataFrame(rows, columns=["program", "focus", "score"]).sort_values("score", ascending=False)

def semantic_match(texts, corpus):
    vec = TfidfVectorizer()
    all_text = corpus + texts
    tfidf = vec.fit_transform(all_text)
    scores = cosine_similarity(tfidf[-len(texts):], tfidf[:-len(texts)])
    mean_scores = np.mean(scores, axis=0)
    ranked = sorted(zip(corpus, mean_scores), key=lambda x: x[1], reverse=True)
    return pd.DataFrame(ranked, columns=["focus_term", "similarity"])