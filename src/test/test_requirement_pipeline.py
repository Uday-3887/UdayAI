
import pandas as pd

from src.pipeline.requirement_pipeline import (
    prepare_requirement_pipeline,
    execute_requirement_pipeline
)

df = pd.DataFrame({
    "Date": ["2026-01-01", "2026-01-15", "2026-02-01"],
    "Sales": [1000, 2000, 1500],
    "Customer ID": ["C101", "C102", "C101"],
    "Profit": [200, 500, 300],
    "Product": ["Laptop", "Mobile", "Laptop"]
})


requirement = """
Calculate profit margin and identify top 10 customers.
"""


# Prepare
prepared = prepare_requirement_pipeline(
    df,
    requirement
)

print("\n===== REQUIREMENT PIPELINE =====")

print("Detected Tasks:")

for task in prepared["requirement_result"]["detected_tasks"]:
    print(task["requirement_id"], task["status"])

print("\nFormula Suggestions:")

for formula in prepared["formula_suggestions"]:
    print(formula["id"], formula["status"])


# Execute approved formulas
approved_ids = ["profit_margin"]

result = execute_requirement_pipeline(
    df,
    prepared,
    approved_ids
)

print("\n===== EXECUTION REPORT =====")
print(result["execution_report"])

print("\n===== UPDATED DATASET =====")
print(result["data"])

print("\nTotal Columns:", result["total_columns"])

print("\nINTEGRATION TEST COMPLETED!")
