"""How many hours long is a shift from 10 pm until 6 am tomorrow?

Use full dates and times. Duration can be a model input if calculated from the planned schedule.
"""

import pandas as pd

start = pd.to_datetime(pd.Series(["2026-12-01 08:00", "2026-12-01 22:00"]))
end = pd.to_datetime(pd.Series(["2026-12-01 16:00", "2026-12-02 06:00"]))
duration = end - start
print("Time differences:", duration.tolist())
# dt operates on each time difference. There are 3600 seconds per hour.
print("Scheduled hours:", (duration.dt.total_seconds() / 3600).tolist())

# Expected: Both shifts last 8 hours, including the one crossing midnight.
# Try it: Move the night shift end to 07:30. What is its duration now?
