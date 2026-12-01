"""Can you attach machine capacity without deleting a shift whose machine is missing from the catalog?

Match by machine ID. A left join keeps every shift so missing catalog entries remain visible.
"""

import pandas as pd

shifts = pd.DataFrame({"shift": [101, 102, 103], "machine": ["A", "B", "C"]})
catalog = pd.DataFrame({"machine": ["B", "A"], "capacity_kw": [50, 30]})
joined = shifts.merge(catalog, on="machine", how="left")
print(joined)
print("Missing catalog entries:")
print(joined.loc[joined["capacity_kw"].isna(), "machine"].tolist())

# Expected: Capacities for A, B, C are 30, 50, missing. All three shifts survive.
# Try it: Try how='inner'. Which machine disappears? Why could that bias a training set?
