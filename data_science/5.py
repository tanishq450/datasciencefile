import pandas as pd
import numpy as np


data = {
    'Name': ['A', 'B', 'C'],
    'Age': [21, 22, 23],
    'City': ['Delhi', 'Mumbai', 'Pune']
}

df = pd.DataFrame(data)

# Rename column
df = df.rename(columns={'Age': 'Years'})
print(df)

# Delete column
df = df.drop(columns=['City'])
print(df)

# Delete row
df = df.drop(index=1)
print(df)