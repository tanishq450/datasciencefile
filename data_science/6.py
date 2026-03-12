import pandas as pd
import numpy as np


data = pd.Series([2, 4, 6, 3, 5])

print("Cumulative Sum")
print(data.cumsum())

print("Cumulative Product")
print(data.cumprod())

print("Cumulative Minimum")
print(data.cummin())

print("Cumulative Maximum")
print(data.cummax())