

import pandas as pd

rows = pd.DataFrame({"shift": [101, 101, 102, 103], "machine": ["A"] * 4,
                     "kwh": [60, 60, 0, None]})
print("Original rows:", len(rows))
print("Repeated whole rows:", rows.duplicated().sum())
clean = rows.drop_duplicates()
print("After removing the repeated row:")
print(clean)
print("Missing readings:", clean["kwh"].isna().sum())

