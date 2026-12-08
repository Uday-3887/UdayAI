
import pandas as pd

from src.business_analysis.business_analyzer import (
    run_business_analysis
)


df = pd.DataFrame({
    "Date": [
        "2026-01-01",
        "2026-01-15",
        "2026-02-01",
        "2026-02-15",
        "2026-03-01"
    ],
    "Sales": [1000, 2000, 1500, 3000, 2500],
    "Profit": [200, 500, 300, 800, 600],
    "Customer ID": [
        "C101", "C102", "C101", "C103", "C102"
    ],
    "Product": [
        "Laptop", "Mobile", "Laptop", "Tablet", "Mobile"
    ]
})


print("\n===== UDAY AI BUSINESS ANALYSIS =====")

result = run_business_analysis(
    df,
    top_n=10
)

print("\nSTATUS:")
print(result["status"])

print("\n===== BUSINESS KPIs =====")

for key, value in result["kpis"].items():
    print(f"{key}: {value}")

print("\n===== TOP CUSTOMERS =====")

print(
    result["customer_analysis"]["top_customers"]
)

print("\n===== MONTHLY SALES TRENDS =====")

print(
    result["trend_analysis"]["monthly_trends"]
)

print("\n===== BUSINESS INSIGHTS =====")

for insight in result["business_insights"]:
    print("-", insight)

print("\n===== INTEGRATION TEST PASSED =====")
