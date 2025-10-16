import pandas as pd

def build_grant_catalog():
    return pd.DataFrame({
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