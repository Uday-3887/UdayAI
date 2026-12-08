
import pandas as pd

from src.validator.data_validator import validate_dataset


# ==========================================
# TEST DATA
# ==========================================

data = {
    "Customer ID": ["C101", "C102", "C103", "C104", "C104"],
    "Product": ["Mobile", "Laptop", "Headphones", "Keyboard", "Keyboard"],
    "Sales": [25000, 50000, -3000, "ABC", 15000],
    "Profit": [5000, 10000, 600, 1000, 1000],
    "Quantity": [2, 5, 3, 1, 1],
    "Unit Price": [1000, 2000, 500, 0, 0]
}

df = pd.DataFrame(data)

print("\n===== TEST 1: DATASET VALIDATION =====")

report = validate_dataset(
    df,
    required_columns=["Customer ID", "Sales", "Profit"],
    positive_columns=["Unit Price"]
)

print("\n===== DATA QUALITY REPORT =====")

for key, value in report.items():
    print(f"{key}: {value}")


# ==========================================
# TEST 2: DUPLICATE DETECTION
# ==========================================

print("\n===== TEST 2: DUPLICATE DETECTION =====")

assert report["duplicate_rows"] == 0

print("Duplicate detection PASSED!")


# ==========================================
# TEST 3: INVALID NUMERIC DETECTION
# ==========================================

print("\n===== TEST 3: INVALID NUMERIC VALUES =====")

assert report["invalid_numeric_values"]["Sales"] == 1

print("Invalid numeric detection PASSED!")


# ==========================================
# TEST 4: NEGATIVE VALUE DETECTION
# ==========================================

print("\n===== TEST 4: NEGATIVE VALUE DETECTION =====")

assert report["negative_values"]["Sales"] == 1

print("Negative value detection PASSED!")


# ==========================================
# TEST 5: ZERO VALUE DETECTION
# ==========================================

print("\n===== TEST 5: ZERO VALUE DETECTION =====")

assert report["zero_values"]["Unit Price"] == 2

print("Zero value detection PASSED!")


# ==========================================
# TEST 6: ORIGINAL DATA PROTECTION
# ==========================================

print("\n===== TEST 6: ORIGINAL DATA PROTECTION =====")

assert df.loc[2, "Sales"] == -3000
assert df.loc[3, "Sales"] == "ABC"

print("Original dataset protection PASSED!")


# ==========================================
# FINAL RESULT
# ==========================================

print("\nALL VALIDATOR TESTS PASSED!")
