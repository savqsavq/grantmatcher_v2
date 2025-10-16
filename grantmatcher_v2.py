import pandas as pd

grants = pd.DataFrame({
    "program":["CDFI","BEA","SDLP","ECIP"],
    "focus":["finance","community","housing","capital"]
})
keywords = ["finance","housing"]
result = grants[grants.focus.isin(keywords)]
print(result)