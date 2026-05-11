import pandas as pd

# Example data – replace or extend as needed
sales_data = {
    "category": ["Electronics", "Electronics", "Clothing", "Clothing", "Food", "Food"],
    "item": ["Phone", "Laptop", "Shirt", "Jeans", "Apple", "Bread"],
    "expenditure": [699, 1199, 45, 60, 1.2, 2.5]
}
QtrSales = pd.DataFrame(sales_data)

# Group by category and compute average expenditure
avg_expenditure = QtrSales.groupby("category")["expenditure"].mean()

print("--- Average expenditure per category ---")
for cat, avg in avg_expenditure.items():
    print(f"{cat}: {avg:.2f}")