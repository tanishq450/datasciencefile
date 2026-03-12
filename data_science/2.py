import pandas as pd
import numpy as np


data = pd.Series([10, 20, 30, 40, 50, 60, 70, 80])

percentile_75 = data.quantile(0.75)
result = data[data > percentile_75]

print("75th percentile:", percentile_75)
print("Values above 75th percentile:")
print(result)