import pandas as pd
import numpy as np



data = pd.Series([45, 12, 78, 23, 56])

sorted_series = data.sort_values()

print("Original Series:")
print(data)

print("Sorted Series:")
print(sorted_series)