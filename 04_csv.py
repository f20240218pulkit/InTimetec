"""A supervisor needs a CSV of shifts where the forecast missed by at least 10 kWh. Which rows go into it?

Read the supplied CSV, calculate a difference, and export the exceptions so someone else can inspect them.
"""

from pathlib import Path
import pandas as pd

# Find files beside this script even when run from a different folder.
folder = Path(__file__).resolve().parent
shifts = pd.read_csv(folder / "shifts.csv")
shifts["error_kwh"] = (shifts["forecast"] - shifts["actual"]).abs()
misses = shifts[shifts["error_kwh"] >= 10]
report = folder / "misses.csv"
misses.to_csv(report, index=False)
print("Saved rows read back from disk:")
print(pd.read_csv(report))

# Expected: Two rows are saved: shifts 102 and 103. Shift 102 is exactly on the cutoff.
# Try it: Change >= to >. Which row disappears and why?
