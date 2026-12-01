
import pandas as pd

meters = pd.DataFrame({"reading": ["500", "2", "offline"], "unit": ["W", "kW", "W"]})
# Invalid text becomes a missing number. Keep the original column for inspection.
meters["kw"] = pd.to_numeric(meters["reading"], errors="coerce")
in_watts = meters["unit"] == "W"
meters.loc[in_watts, "kw"] = meters.loc[in_watts, "kw"] / 1000
print(meters)
print("Missing:", meters["kw"].isna().sum())
print("Mean kW:", meters["kw"].mean())

