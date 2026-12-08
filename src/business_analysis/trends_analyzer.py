
import pandas as pd


def analyze_monthly_trends(
    df,
    date_column="Date",
    sales_column="Sales",
    profit_column="Profit"
):
    if df is None or df.empty:
        raise ValueError("Dataset is empty.")

    required = [date_column, sales_column]

    missing = [c for c in required if c not in df.columns]

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    data = df.copy()

    data[date_column] = pd.to_datetime(
        data[date_column], errors="coerce"
    )

    data[sales_column] = pd.to_numeric(
        data[sales_column], errors="coerce"
    )

    data = data.dropna(
        subset=[date_column, sales_column]
    )

    if data.empty:
        return {
            "monthly_trends": pd.DataFrame(),
            "best_sales_month": None,
            "lowest_sales_month": None,
            "growth_rate": None
        }

    aggregations = {sales_column: "sum"}

    has_profit = profit_column in data.columns

    if has_profit:
        data[profit_column] = pd.to_numeric(
            data[profit_column], errors="coerce"
        )
        aggregations[profit_column] = "sum"

    data["Month"] = data[date_column].dt.to_period("M")

    trends = (
        data.groupby("Month")
        .agg(aggregations)
        .reset_index()
    )

    trends["Month"] = trends["Month"].astype(str)

    if has_profit:
        trends["Profit Margin (%)"] = (
            trends[profit_column]
            .div(trends[sales_column].where(
                trends[sales_column] != 0
            ))
            .mul(100)
            .fillna(0)
            .round(2)
        )

    trends = trends.sort_values("Month").reset_index(drop=True)

    best_month = trends.loc[
        trends[sales_column].idxmax()
    ].to_dict()

    lowest_month = trends.loc[
        trends[sales_column].idxmin()
    ].to_dict()

    growth_rate = None

    if len(trends) >= 2:
        previous = trends.iloc[-2][sales_column]
        current = trends.iloc[-1][sales_column]

        if previous != 0:
            growth_rate = round(
                ((current - previous) / abs(previous)) * 100,
                2
            )

    return {
        "monthly_trends": trends,
        "best_sales_month": best_month,
        "lowest_sales_month": lowest_month,
        "growth_rate": growth_rate
    }
