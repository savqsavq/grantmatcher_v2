import pandas as pd

def summarize_awards(df):
    grouped = df.groupby("focus")[["max_award"]].mean().round(0)
    pivot = df.pivot_table(index="focus", values="max_award", aggfunc=["mean", "max", "count"])
    return grouped, pivot

def categorize_recency(df):
    df["year_bin"] = pd.cut(df["year"], bins=[2020, 2022, 2024, 2025], labels=["old", "recent", "current"])
    return df.groupby("year_bin")[["max_award"]].mean().round(0)