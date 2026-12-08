
import pandas as pd

from src.transformer.data_transformer import transform_dataset

data = {
    "Customer ID": ["C101", "C102", "C103"],
    "Sales": [25000, 50000, 3000],
    "Profit": [5000, 10000, 600]
}

df = pd.DataFrame(data)

print("\n===== TEST A: NEW COLUMNS =====")

result_a, report_a = transform_dataset(df)

print(result_a)
print(report_a)

print("\n===== TEST B: EXISTING COLUMNS =====")

result_b, report_b = transform_dataset(result_a)

print(result_b)
print(report_b)

assert report_a["total_created"] == 3
assert report_b["total_created"] == 0
assert report_b["total_skipped"] == 3

print("\nALL TESTS PASSED!")
