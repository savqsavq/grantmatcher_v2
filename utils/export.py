def export_results(grants, result, similar, semantic):
    grants.to_csv("grant_catalog.csv", index=False)
    result.to_csv("grant_keyword_hits.csv", index=False)
    similar.to_csv("grant_focus_similarity.csv", index=False)
    semantic.to_csv("grant_semantic_map.csv", index=False)
    print("exports complete → 4 csv files")