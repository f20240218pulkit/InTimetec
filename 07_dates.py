
import pandas as pd

start = pd.to_datetime(pd.Series(["2026-12-01 08:00", "2026-12-01 22:00"]))
end = pd.to_datetime(pd.Series(["2026-12-01 16:00", "2026-12-02 06:00"]))
duration = end - start
print("Time differences:", duration.tolist())
# dt operates on each time difference. There are 3600 seconds per hour.
print("Scheduled hours:", (duration.dt.total_seconds() / 3600).tolist())
