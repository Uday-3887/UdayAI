
import pandas as pd

from src.requirement_engine.column_mapper import (
    map_dataset_columns,
    map_requirement_columns,
    validate_column_mapping
)

df = pd.DataFrame({
    "Order Date": ["2026-01-01", "2026-01-02"],
    "Customer ID": [101, 102],
    "Sales": [5000, 7000],
    "Profit": [1000, 2000],
    "Quantity": [5, 7],
    "Product Name": ["Laptop", "Mobile"]
})

requirement = (
    "Analyze monthly sales, calculate profit margin "
    "and identify top 10 customers."
)

print("ALL COLUMN MAPPINGS:")
print(map_dataset_columns(df))

print("\nREQUIREMENT MAPPINGS:")
mapping = map_requirement_columns(df, requirement)
print(mapping)

print("\nVALIDATION:")
print(validate_column_mapping(df, mapping))
