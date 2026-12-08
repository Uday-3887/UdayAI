
import pandas as pd

from src.business_analysis.kpi_engine import (
    calculate_business_kpis
)

df = pd.DataFrame({
    "Date": [
        "2026-01-01",
        "2026-01-15",
        "2026-02-01"
    ],
    "Sales": [1000, 2000, 1500],
    "Profit": [200, 500, 300],
    "Customer ID": ["C101", "C102", "C101"]
})

result = calculate_business_kpis(df)

print("\n===== BUSINESS KPI REPORT =====")

for key, value in result.items():
    print(f"{key}: {value}")

print("\nKPI ENGINE TEST COMPLETED!")
