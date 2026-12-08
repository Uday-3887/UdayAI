
import pandas as pd

from src.formula_engine.formula_engine import (
    suggest_formulas,
    apply_approved_formulas
)


# Sample business dataset

data = {
    "Customer ID": ["C101", "C102", "C103"],
    "Sales": [25000, 50000, 3000],
    "Profit": [5000, 10000, 600],
    "Quantity": [2, 5, 3],
    "Unit Price": [1000, 2000, 500],
    "Cost": [1000, 5000, 800]
}

df = pd.DataFrame(data)


# --------------------------------
# TEST 1: AI AUTOMATIC MODE
# --------------------------------

print("\n===== TEST 1: AUTOMATIC MODE =====")

suggestions = suggest_formulas(df, mode="automatic")

for item in suggestions:
    print(item)


# --------------------------------
# TEST 2: USER INSTRUCTION MODE
# --------------------------------

print("\n===== TEST 2: USER MODE =====")

user_suggestions = suggest_formulas(
    df,
    mode="user",
    instruction="Calculate profit margin using Sales and Profit"
)

for item in user_suggestions:
    print(item)


# --------------------------------
# TEST 3: USER APPROVAL
# --------------------------------

print("\n===== TEST 3: APPLY APPROVED FORMULAS =====")

approved_ids = ["profit_margin", "revenue"]

result_df, report = apply_approved_formulas(
    df,
    approved_ids
)

print(result_df)
print(report)


# --------------------------------
# TEST 4: NET PROFIT
# --------------------------------

print("\n===== TEST 4: NET PROFIT =====")

net_profit_suggestions = suggest_formulas(
    result_df,
    mode="automatic"
)

for item in net_profit_suggestions:
    print(item)

result_df, net_report = apply_approved_formulas(
    result_df,
    ["net_profit"]
)

print(result_df)
print(net_report)


# --------------------------------
# TEST 5: DUPLICATE PREVENTION
# --------------------------------

print("\n===== TEST 5: DUPLICATE PREVENTION =====")

duplicate_df, duplicate_report = apply_approved_formulas(
    result_df,
    ["profit_margin", "revenue", "net_profit"]
)

print(duplicate_report)

assert duplicate_report["total_applied"] == 0
assert duplicate_report["total_skipped"] == 3

print("\nALL FORMULA ENGINE TESTS PASSED!")
