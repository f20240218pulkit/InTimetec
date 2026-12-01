"""Can an energy forecast look perfect on average while missing every prediction?

Compare signed error with mean absolute error (MAE). Each array position is the same shift in both arrays.
"""

import numpy as np

actual = np.array([100, 100, 100, 100])
predicted = np.array([90, 110, 90, 110])
errors = predicted - actual
print("Errors in kWh:", errors)
print("Average signed error:", errors.mean())
# Absolute value turns -10 into 10 before averaging.
print("Mean absolute error:", np.abs(errors).mean())

# Expected: Average signed error is 0 kWh. MAE is 10 kWh.
# Try it: Change the last prediction to 100. What happens to each average?
