def weighted_score(row, priorities):
    score = 0
    if row.focus in priorities:
        score += 2
    if "CDFI" in row.program:
        score += 1
    if row.max_award > 1_000_000:
        score += 1
    return score

def apply_priority_scores(df, priorities):
    df["priority_score"] = df.apply(lambda r: weighted_score(r, priorities), axis=1)
    return df