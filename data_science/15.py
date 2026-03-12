import pandas as pd

data = {
    'Sales': [100, 150, 200, 250, 300],
    'Profit': [20, 30, 50, 60, 80]
}

df = pd.DataFrame(data)

print(df.kurt())