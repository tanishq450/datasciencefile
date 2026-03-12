import pandas as pd

population = pd.Series({
    'Delhi': 19000000,
    'Mumbai': 29000000,
    'Bangalore': 12500000,
    'Chennai': 10000000
})

avg_income = pd.Series({
    'Delhi': 950000,
    'Mumbai': 1100000,
    'Bangalore': 720000,
    'Chennai': 650000
})

income_per_capita = avg_income / population
print(income_per_capita)