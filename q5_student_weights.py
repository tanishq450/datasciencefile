import pandas as pd

students = pd.DataFrame({
    "name": ["Alice", "Bob", "Charlie", "David", "Eva"],
    "age": [20, 21, 19, 22, 20],
    "weight": [55, 68, 62, 70, 58]
})

# Select weight of first (index 0) and fourth (index 3) rows
selected_weights = students.loc[[0, 3], "weight"]

print("--- Weight of first and fourth students ---")
for w in selected_weights:
    print(w)