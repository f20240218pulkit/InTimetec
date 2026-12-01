"""At shift start, which columns can you use to predict electricity usage?

A feature is a clue available when predicting. The target is the historical answer. Meter end readings only arrive after the shift.
"""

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

# Expected: Shift 101 has inputs 8 hours and 30 kW. Its target is 120 kWh.
# Try it: Would including meter_end let you learn something unavailable at shift start? Explain in the tracker.
