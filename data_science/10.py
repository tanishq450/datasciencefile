import pandas as pd
import numpy as np

data = {
    'Name': ['Aman', 'Riya'],
    'Marks': [85, 90]
}

df = pd.DataFrame(data)

# Add row
df.loc[2] = ['Karan', 88]
print("After Adding Row:")
print(df)

# Modify row
df.loc[1] = ['Riya', 95]
print("After Modifying Row:")
print(df)