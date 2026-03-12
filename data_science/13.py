import pandas as pd

data = {
    'Salary': [35000, 42000, 50000, 60000, 75000],
    'Experience': [2, 4, 6, 8, 10]
}

df = pd.DataFrame(data)

print(df.quantile([0.25, 0.5, 0.75]))
print(df.var())