
import pandas as pd


def calculate_business_kpis(
    df,
    sales_column="Sales",
    profit_column="Profit",
    customer_column="Customer ID",
    order_column="Order ID"
):
    """
    Calculate important business KPIs.
    """

    if df is None or df.empty:
        raise ValueError("Dataset is empty.")

    result = {}

    # Validate Sales column
    if sales_column not in df.columns:
        raise ValueError(f"{sales_column} column not found.")

    # Convert numerical columns safely
    sales = pd.to_numeric(df[sales_column], errors="coerce")
    total_sales = sales.sum()

    result["total_sales"] = round(float(total_sales), 2)

    # Average Sales
    result["average_sales"] = round(
        float(sales.mean()), 2
    ) if sales.notna().any() else 0

    # Total Profit
    if profit_column in df.columns:
        profit = pd.to_numeric(
            df[profit_column], errors="coerce"
        )

        total_profit = profit.sum()

        result["total_profit"] = round(
            float(total_profit), 2
        )

        # Overall Profit Margin
        if total_sales != 0:
            margin = (total_profit / total_sales) * 100
        else:
            margin = 0

        result["profit_margin"] = round(
            float(margin), 2
        )

    else:
        result["total_profit"] = None
        result["profit_margin"] = None

    # Total Customers
    if customer_column in df.columns:
        result["total_customers"] = int(
            df[customer_column].nunique()
        )
    else:
        result["total_customers"] = None

    # Total Transactions
    if order_column in df.columns:
        result["total_transactions"] = int(
            df[order_column].nunique()
        )
    else:
        result["total_transactions"] = None

    return result
