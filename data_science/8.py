import pandas as pd
import numpy as np


data = {
    'A': [10, 20, 30, 40],
    'B': [5, 15, 25, 35]
}

df = pd.DataFrame(data)

mad = (df - df.mean()).abs().mean()

print("Mean Absolute Deviation:")
print(mad)