import pandas as pd

shifts = pd.DataFrame({"shift": [101, 102, 103], "machine": ["A", "B", "C"]})
catalog = pd.DataFrame({"machine": ["B", "A"], "capacity_kw": [50, 30]})
joined = shifts.merge(catalog, on="machine", how="left")
print(joined)
print("Missing catalog entries:")
print(joined.loc[joined["capacity_kw"].isna(), "machine"].tolist())


