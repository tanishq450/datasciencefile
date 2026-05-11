import pandas as pd

# Temperature series for four weeks (7 days each)
Temp1 = pd.Series([22, 24, 23, 25, 21, 20, 22], name="Week1")
Temp2 = pd.Series([23, 25, 24, 26, 22, 21, 23], name="Week2")
Temp3 = pd.Series([21, 23, 22, 24, 20, 19, 21], name="Week3")
Temp4 = pd.Series([24, 26, 25, 27, 23, 22, 24], name="Week4")

print("--- Weekly average temperatures ---")
for i, wk in enumerate([Temp1, Temp2, Temp3, Temp4], start=1):
    print(f"Week {i} average: {wk.mean():.2f} °C")

# Monthly average across all weeks
month_series = pd.concat([Temp1, Temp2, Temp3, Temp4])
print(f"Entire month average temperature: {month_series.mean():.2f} °C")