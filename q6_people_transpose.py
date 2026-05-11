import pandas as pd

people = pd.DataFrame({
    "name": ["Sam", "Lara", "Mike"],
    "age": [25, 28, 22],
    "weight": [80, 65, 75]
})

print("--- Original DataFrame (3 people) ---")
print(people.to_string(index=False))

print("\n--- Transposed DataFrame ---")
print(people.T.to_string())