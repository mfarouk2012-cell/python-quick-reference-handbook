import numpy as np
import pandas as pd

counts = np.array([2, 4, 6])
days = ["Mon", "Tue", "Wed"]
table = pd.DataFrame({"orders": counts}, index=days)

print(counts.mean())
print(table["orders"].sum())
print(table.loc["Tue", "orders"])
