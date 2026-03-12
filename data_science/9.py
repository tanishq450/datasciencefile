import pandas as pd
import numpy as np

data = {
    'Math': [80, 90, 75, 60],
    'Physics': [85, 70, 80, 65],
    'Chemistry': [78, 88, 82, 72]
}

df = pd.DataFrame(data)

subset = df[['Math', 'Physics']]

print("Mean:")
print(subset.mean())

print("Max:")
print(subset.max())