import pandas as pd

data = {
    'Orders': [120, 150, 180, 200, 170],
    'Revenue': [5000, 7000, 6500, 8000, 7200],
    'Customers': [80, 95, 100, 110, 105]
}

df = pd.DataFrame(data)

print("Mean:")
print(df.mean())
print("Median:")
print(df.median())
print("Mode:")
print(df.mode())