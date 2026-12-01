"""Can you calculate mean power when meters export both watts and kilowatts?

A model needs numbers in consistent units. Inspect failed conversions before calculating an average.
"""

import pandas as pd

meters = pd.DataFrame({"reading": ["500", "2", "offline"], "unit": ["W", "kW", "W"]})
# Invalid text becomes a missing number. Keep the original column for inspection.
meters["kw"] = pd.to_numeric(meters["reading"], errors="coerce")
in_watts = meters["unit"] == "W"
meters.loc[in_watts, "kw"] = meters.loc[in_watts, "kw"] / 1000
print(meters)
print("Missing:", meters["kw"].isna().sum())
print("Mean kW:", meters["kw"].mean())

# Expected: 500 W becomes 0.5 kW, 2 kW stays 2. Mean of valid readings is 1.25 kW. One reading needs review.
# Try it: Add a valid zero reading. Predict how it changes the mean.
