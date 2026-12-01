"""The export shows four records. Did four separate shifts happen?

The same machine can legitimately appear more than once. Examine whole rows, shift IDs and missing values separately.
"""

import pandas as pd

rows = pd.DataFrame({"shift": [101, 101, 102, 103], "machine": ["A"] * 4,
                     "kwh": [60, 60, 0, None]})
print("Original rows:", len(rows))
print("Repeated whole rows:", rows.duplicated().sum())
clean = rows.drop_duplicates()
print("After removing the repeated row:")
print(clean)
print("Missing readings:", clean["kwh"].isna().sum())

# Expected: Three distinct shifts remain. Shift 103 has an unknown reading; shift 102 recorded a real zero.
# Try it: What would go wrong if you removed duplicates using only the machine column?
