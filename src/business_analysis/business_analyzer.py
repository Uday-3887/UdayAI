
from src.business_analysis.kpi_engine import (
    calculate_business_kpis
)

from src.business_analysis.customer_analyzer import (
    analyze_customers
)

from src.business_analysis.trends_analyzer import (
    analyze_monthly_trends
)

from src.business_analysis.insight_generator import (
    generate_business_insights
)


def run_business_analysis(
    df,
    sales_column="Sales",
    profit_column="Profit",
    customer_column="Customer ID",
    date_column="Date",
    top_n=10
):
    if df is None or df.empty:
        raise ValueError("Dataset is empty.")

    # 1. KPI Analysis
    kpis = calculate_business_kpis(
        df,
        sales_column=sales_column,
        profit_column=profit_column,
        customer_column=customer_column
    )

    # 2. Customer Analysis
    customers = analyze_customers(
        df,
        customer_column=customer_column,
        sales_column=sales_column,
        profit_column=profit_column,
        top_n=top_n
    )

    # 3. Trend Analysis
    trends = analyze_monthly_trends(
        df,
        date_column=date_column,
        sales_column=sales_column,
        profit_column=profit_column
    )

    # 4. Automatic Insights
    insights = generate_business_insights(
        kpis,
        customers,
        trends
    )

    return {
        "status": "completed",
        "kpis": kpis,
        "customer_analysis": customers,
        "trend_analysis": trends,
        "business_insights": insights
    }
