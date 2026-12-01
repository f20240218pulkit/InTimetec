

import pandas as pd

shifts = pd.DataFrame({
    "shift_id": [101, 102, 103], "scheduled_hours": [8, 4, 6],
    "capacity_kw": [30, 20, 25], "meter_start": [500, 620, 700],
    "meter_end": [620, 660, 790]
})
X = shifts[["scheduled_hours", "capacity_kw"]]
y = shifts["meter_end"] - shifts["meter_start"]
print("Inputs available at shift start:")
print(X)
print("Historical energy used (kWh):", y.tolist())

