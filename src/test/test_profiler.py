
import pandas as pd

from src.profiling.data_profiler import profile_dataset


data = {
    "Customer ID": ["C101", "C102", "C101", "C103", "C102"],
    "Product": ["Mobile", "Laptop", "Headphones", "Keyboard", None],
    "Sales": [25000, 50000, 3000, None, 15000],
    "Profit": [5000, 10000, 600, 1000, 3000]
}

df = pd.DataFrame(data)

result = profile_dataset(df)

print("\n===== DATASET OVERVIEW =====")
print(result["overview"])

print("\n===== COLUMN PROFILE =====")
print(result["column_profile"])

print("\n===== NUMERIC SUMMARY =====")
print(result["numeric_summary"])

print("\n===== CATEGORICAL SUMMARY =====")
print(result["categorical_summary"])
print("\n===== DATA QUALITY CHECK =====")

print("Total Rows:", len(df))
print("Total Columns:", len(df.columns))

print("Missing Values:")
print(df.isnull().sum())

print("Total Missing Cells:", df.isnull().sum().sum())

print("Duplicate Rows:", df.duplicated().sum())