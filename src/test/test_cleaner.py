
import pandas as pd

from src.data_cleaner.cleaner import clean_dataset


data = {
    "Customer ID": [
        "C101",
        "C102",
        "C101",
        "C103",
        "C102",
        "C101"
    ],

    "Product": [
        "Mobile",
        "Laptop",
        "Headphones",
        "Keyboard",
        None,
        "Mobile"
    ],

    "Sales": [
        25000,
        50000,
        3000,
        None,
        15000,
        25000
    ],

    "Profit": [
        5000,
        10000,
        600,
        1000,
        3000,
        5000
    ]
}

df = pd.DataFrame(data)

print("\n===== ORIGINAL DATASET =====")
print(df)

cleaned_df, report = clean_dataset(df)

print("\n===== CLEANED DATASET =====")
print(cleaned_df)

print("\n===== CLEANING REPORT =====")

for key, value in report.items():
    print(f"{key}: {value}")

print("\n===== FINAL MISSING VALUES =====")
print(cleaned_df.isnull().sum())

