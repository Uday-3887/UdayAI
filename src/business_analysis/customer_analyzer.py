
import pandas as pd


def analyze_customers(
    df,
    customer_column="Customer ID",
    sales_column="Sales",
    profit_column="Profit",
    top_n=10
):
    if df is None or df.empty:
        raise ValueError("Dataset is empty.")

    required = [customer_column, sales_column]

    missing = [col for col in required if col not in df.columns]

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    if top_n <= 0:
        raise ValueError("top_n must be greater than zero.")

    data = df.copy()

    data[sales_column] = pd.to_numeric(
        data[sales_column], errors="coerce"
    )

    aggregations = {
        sales_column: "sum"
    }

    if profit_column in data.columns:
        data[profit_column] = pd.to_numeric(
            data[profit_column], errors="coerce"
        )
        aggregations[profit_column] = "sum"

    customer_summary = (
        data.dropna(subset=[customer_column])
        .groupby(customer_column)
        .agg(aggregations)
        .reset_index()
    )

    customer_summary = customer_summary.sort_values(
        by=sales_column,
        ascending=False
    )

    if profit_column in customer_summary.columns:
        customer_summary["Profit Margin (%)"] = (
            customer_summary[profit_column]
            .div(customer_summary[sales_column].where(
                customer_summary[sales_column] != 0
            ))
            .mul(100)
            .fillna(0)
            .round(2)
        )

    top_customers = customer_summary.head(top_n)

    return {
        "top_customers": top_customers,
        "total_customers": len(customer_summary),
        "highest_revenue_customer": (
            customer_summary.iloc[0].to_dict()
            if not customer_summary.empty else None
        ),
        "lowest_revenue_customer": (
            customer_summary.iloc[-1].to_dict()
            if not customer_summary.empty else None
        )
    }
