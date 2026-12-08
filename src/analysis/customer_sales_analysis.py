
import pandas as pd


def clean_missing_values(
    df,
    date_column=None,
    numeric_columns=None,
    numeric_strategy="keep"
):
    """
    Clean missing values on a copy of the original DataFrame.

    Financial values are preserved by default.
    """

    cleaned = df.copy(deep=True)
    numeric_columns = set(numeric_columns or [])
    audit = []

    original_missing = {
        col: int(df[col].isna().sum())
        for col in df.columns
    }

    # Convert the selected date column.
    if date_column is not None:
        original = cleaned[date_column].copy()
        parsed = pd.to_datetime(original, errors="coerce")

        invalid_dates = int(
            (original.notna() & parsed.isna()).sum()
        )

        cleaned[date_column] = parsed

        if invalid_dates:
            audit.append({
                "column": str(date_column),
                "missing_before": original_missing[date_column],
                "missing_after": int(parsed.isna().sum()),
                "action": (
                    f"Converted dates; {invalid_dates} invalid "
                    "date values retained as missing"
                )
            })

    # Convert selected financial columns to numeric.
    for col in numeric_columns:
        if col not in cleaned.columns:
            continue

        original = cleaned[col].copy()
        converted = pd.to_numeric(original, errors="coerce")

        invalid_numbers = int(
            (original.notna() & converted.isna()).sum()
        )

        cleaned[col] = converted

        if invalid_numbers:
            audit.append({
                "column": str(col),
                "missing_before": original_missing[col],
                "missing_after": int(converted.isna().sum()),
                "action": (
                    f"Converted to numeric; "
                    f"{invalid_numbers} invalid values flagged"
                )
            })

    # Handle remaining missing values.
    for col in cleaned.columns:
        missing = int(cleaned[col].isna().sum())

        if missing == 0:
            continue

        action = ""

        if col == date_column:
            action = "Missing dates retained; excluded from monthly analysis"

        elif pd.api.types.is_numeric_dtype(cleaned[col]):

            if col not in numeric_columns:
                action = "Numeric missing values retained"

            elif numeric_strategy == "median":
                median_value = cleaned[col].median()

                if pd.notna(median_value):
                    cleaned[col] = cleaned[col].fillna(median_value)
                    action = "Missing numeric values filled with median"
                else:
                    action = "All values missing; retained"

            elif numeric_strategy == "zero":
                cleaned[col] = cleaned[col].fillna(0)
                action = "Missing numeric values filled with zero"

            else:
                action = "Missing numeric values retained"

        else:
            cleaned[col] = cleaned[col].fillna("Unknown")
            action = "Missing categorical values filled with Unknown"

        audit.append({
            "column": str(col),
            "missing_before": original_missing[col],
            "missing_after": int(cleaned[col].isna().sum()),
            "action": action
        })

    audit_df = pd.DataFrame(
        audit,
        columns=[
            "column",
            "missing_before",
            "missing_after",
            "action"
        ]
    )

    return cleaned, audit_df


def run_customer_sales_analysis(
    df,
    date_column,
    customer_column,
    sales_column,
    profit_column=None,
    cost_column=None
):
    """
    Execute monthly sales, top customers and profit margin analysis.
    """

    work = df.copy()

    sales = pd.to_numeric(
        work[sales_column],
        errors="coerce"
    )

    # MONTHLY SALES ANALYSIS
    dates = pd.to_datetime(
        work[date_column],
        errors="coerce"
    )

    monthly_data = pd.DataFrame({
        "month": dates.dt.to_period("M").astype("string"),
        "sales": sales
    }).dropna()

    monthly_sales = (
        monthly_data
        .groupby("month", as_index=False)["sales"]
        .sum()
        .sort_values("month")
    )

    # TOP 10 CUSTOMERS
    customers = (
        work[customer_column]
        .fillna("Unknown")
        .astype(str)
        .str.strip()
        .replace("", "Unknown")
    )

    customer_data = pd.DataFrame({
        "customer": customers,
        "sales": sales
    }).dropna(subset=["sales"])

    top_customers = (
        customer_data
        .groupby("customer", as_index=False)
        .agg(
            total_sales=("sales", "sum"),
            transaction_rows=("sales", "count")
        )
        .sort_values("total_sales", ascending=False)
        .head(10)
    )

    # PROFIT MARGIN
    profit_margin = None
    total_profit = None
    margin_revenue = 0.0
    profit_rows = 0

    if profit_column is not None:
        profit = pd.to_numeric(
            work[profit_column],
            errors="coerce"
        )

        valid = sales.notna() & profit.notna()

        margin_revenue = float(sales[valid].sum())
        total_profit = float(profit[valid].sum())
        profit_rows = int(valid.sum())

    elif cost_column is not None:
        cost = pd.to_numeric(
            work[cost_column],
            errors="coerce"
        )

        valid = sales.notna() & cost.notna()

        margin_revenue = float(sales[valid].sum())
        total_profit = float(
            (sales[valid] - cost[valid]).sum()
        )
        profit_rows = int(valid.sum())

    if margin_revenue != 0 and total_profit is not None:
        profit_margin = (
            total_profit / margin_revenue
        ) * 100

    return {
        "total_rows": int(len(work)),
        "total_sales": float(sales.sum()),
        "sales_records": int(sales.notna().sum()),
        "monthly_sales": monthly_sales,
        "top_customers": top_customers,
        "profit_margin": profit_margin,
        "total_profit": total_profit,
        "profit_revenue": margin_revenue,
        "profit_rows": profit_rows
    }
