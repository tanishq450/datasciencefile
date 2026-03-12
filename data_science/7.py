import pandas as pd
import numpy as np


data = {
    'Date': ['2024-01', '2024-01', '2024-02', '2024-02'],
    'Product': ['A', 'B', 'A', 'B'],
    'Sales': [100, 150, 200, 120]
}

df = pd.DataFrame(data)

# Pivot
pivot_df = df.pivot(index='Date', columns='Product', values='Sales')
print("Pivot Table")
print(pivot_df)

# Pivot table with aggregation
pivot_table_df = pd.pivot_table(df, values='Sales', index='Date', columns='Product', aggfunc='sum')
print("Pivot Table with Aggregation")
print(pivot_table_df)