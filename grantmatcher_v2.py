import pandas as pd
import numpy as np
from difflib import SequenceMatcher
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

grants = pd.DataFrame({
    "program": ["CDFI", "BEA", "SDLP", "ECIP", "NMTC", "CDFI-TA", "CDFI-FA"],
    "focus": ["finance", "community", "housing", "capital", "development", "training", "access"],
    "max_award": [5000000, 800000, 1200000, 15000000, 2500000, 200000, 12500000],
    "eligible_entities": [
        "CDFI banks, credit unions, loan funds",
        "banks serving distressed communities",
        "affordable housing developers",
        "CDFIs expanding lending capacity",
        "investment intermediaries",
        "new CDFIs building capacity",
        "certified CDFIs offering financial services"
    ],
    "year": [2024, 2024, 2023, 2021, 2023, 2022, 2024]
})

keywords = ["finance", "housing", "training", "access"]

result = grants[grants.focus.isin(keywords)]
print("keyword matches:")
print(result)

def text_similarity(a, b):
    return SequenceMatcher(None, a.lower(), b.lower()).ratio()

def match_grants_by_focus(user_focus, threshold=0.4):
    matches = []
    for _, row in grants.iterrows():
        score = text_similarity(user_focus, row.focus)
        if score >= threshold:
            matches.append((row.program, row.focus, round(score, 2)))
    return pd.DataFrame(matches, columns=["program", "focus", "score"]).sort_values("score", ascending=False)

user_focus = "community development finance"
similar_focus = match_grants_by_focus(user_focus)
print("\nfocus similarity matches:")
print(similar_focus)

def semantic_match(text_list, corpus):
    vectorizer = TfidfVectorizer()
    all_text = corpus + text_list
    tfidf = vectorizer.fit_transform(all_text)
    scores = cosine_similarity(tfidf[-len(text_list):], tfidf[:-len(text_list)])
    mean_scores = np.mean(scores, axis=0)
    ranked = sorted(zip(corpus, mean_scores), key=lambda x: x[1], reverse=True)
    return pd.DataFrame(ranked, columns=["focus_term", "similarity"])

semantic = semantic_match(["capital access for small business"], list(grants.focus))
print("\nsemantic similarity:")
print(semantic)

def weighted_score(grant_row, priorities):
    score = 0
    if grant_row.focus in priorities:
        score += 2
    if "CDFI" in grant_row.program:
        score += 1
    if grant_row.max_award > 1_000_000:
        score += 1
    return score

priorities = ["finance", "housing", "training"]
grants["priority_score"] = grants.apply(lambda r: weighted_score(r, priorities), axis=1)
print("\npriority scoring:")
print(grants[["program", "focus", "priority_score"]])

top = grants.sort_values("priority_score", ascending=False).head(5)
print("\ntop recommendations:")
print(top[["program", "focus", "max_award"]])

grouped = grants.groupby("focus")[["max_award"]].mean().round(0)
print("\nmean award by focus area:")
print(grouped)

pivot = grants.pivot_table(index="focus", values="max_award", aggfunc=["mean", "max", "count"])
print("\npivot summary:")
print(pivot)

grants["year_bin"] = pd.cut(grants["year"], bins=[2020, 2022, 2024, 2025], labels=["old", "recent", "current"])
year_group = grants.groupby("year_bin")[["max_award"]].mean().round(0)
print("\nmean award by recency:")
print(year_group)

def export_results():
    grants.to_csv("grant_catalog.csv", index=False)
    result.to_csv("grant_keyword_hits.csv", index=False)
    similar_focus.to_csv("grant_focus_similarity.csv", index=False)
    semantic.to_csv("grant_semantic_map.csv", index=False)
    print("\nexports complete → 4 CSV files")

export_results()