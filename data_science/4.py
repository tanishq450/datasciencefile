import pandas as pd
import numpy as np


data = {
    'Name': ['Aman', 'Riya', 'Karan', 'Neha'],
    'Marks': [78, 92, 65, 88]
}

df = pd.DataFrame(data)

sorted_df = df.sort_values(by='Marks')

print(sorted_df)