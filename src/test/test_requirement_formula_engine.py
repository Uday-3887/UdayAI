
import pandas as pd

from src.requirement_engine.requirement_formula_engine import (
    execute_requirement_formulas
)

# Sample dataset
df = pd.DataFrame({
    "Order Date": [
        "2026-01-01",
        "2026-01-15",
        "2026-02-01",
        "2026-02-10",
        "2026-03-05"
    ],
    "Customer ID": [101, 102, 101, 103, 102],
    "Sales": [5000, 7000, 6000, 3000, 8000],
    "Profit": [1000, 2000, 1500, 500, 2500]
})

requirement = """
Analyze monthly sales, identify top 10 customers,
calculate profit margin.
"""

# Execute Formula Engine
result = execute_requirement_formulas(df, requirement)

print("\n========== KPI METRICS ==========")
print(result["metrics"])

print("\n========== COLUMN MAPPING ==========")
print(result["mapping"])

print("\n========== MONTHLY SALES ==========")
print(result["monthly_sales"])

print("\n========== TOP 10 CUSTOMERS ==========")
print(result["top_customers"])

print("\n========== EXECUTED FORMULAS ==========")
for formula in result["executed_formulas"]:
    print("-", formula)

print("\n========== MISSING REQUIREMENTS ==========")
print(result["missing_requirements"])

print("\n========== UPDATED DATASET ==========")
print(result["dataframe"].head())
