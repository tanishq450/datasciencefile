import pandas as pd
import os

# Path to the CSV file – change this if your CSV has a different name/location
csv_path = "sample.csv"

if not os.path.exists(csv_path):
    print(f"CSV file '{csv_path}' not found. Place it in the same directory and rerun the script.")
else:
    df = pd.read_csv(csv_path)
    print("--- CSV file loaded (first few rows) ---")
    print(df.head().to_string(index=False))