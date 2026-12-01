"""Which shift should you investigate first after inspecting actual versus forecast energy?

Look for a large gap between bars. Check its direction using forecast minus actual.
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

shifts = pd.DataFrame({"shift": ["Morning", "Afternoon", "Night"],
                       "actual": [100, 120, 80], "forecast": [102, 119, 105]})
ax = shifts.plot.bar(x="shift", y=["actual", "forecast"], rot=0,
                     color=["#28657b", "#da8236"])
ax.set_ylabel("Energy (kWh)")
ax.set_title("Actual and forecast energy by shift")
plt.tight_layout()
chart = Path(__file__).with_name("energy_by_shift.png")
plt.savefig(chart, dpi=150)
print("Chart saved:", chart.name)
print("Forecast minus actual:", (shifts["forecast"] - shifts["actual"]).tolist())
plt.close()

# Expected: Night is overestimated by 25 kWh. A single observation flags a question; more nights would be needed to establish a pattern.
# Try it: Change Night's forecast to 55. Does the gap grow or does its direction change?
