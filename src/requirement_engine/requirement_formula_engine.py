
import pandas as pd
import re

from src.requirement_engine.column_mapper import map_dataset_columns


# =========================================================
# UDAY AI - REQUIREMENT BASED FORMULA ENGINE
# =========================================================

def normalize_name(name):
    name = str(name).lower().strip()
    name = re.sub(r"[_\-]+", " ", name)
    name = re.sub(r"[^a-z0-9 ]", "", name)
    return " ".join(name.split())


def find_column(df, aliases):
    """Find a dataset column using possible column names."""

    normalized = {
        normalize_name(col): col
        for col in df.columns
    }

    for alias in aliases:
        key = normalize_name(alias)

        if key in normalized:
            return normalized[key]

    return None


def to_numeric_series(series):
    """Convert values to numeric safely."""

    return pd.to_numeric(
        series.astype(str).str.replace(",", "", regex=False),
        errors="coerce"
    )


def execute_requirement_formulas(df, requirement):
    """
    Execute business formulas based on customer requirements.

    Returns:
        dict containing:
            dataframe
            mapping
            metrics
            monthly_sales
            top_customers
            executed_formulas
            missing_requirements
    """

    # -----------------------------------------------------
    # 1. VALIDATE INPUT
    # -----------------------------------------------------

    if df is None:
        raise ValueError("Dataset is not available.")

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    if df.empty:
        raise ValueError("Dataset is empty.")

    if not isinstance(requirement, str) or not requirement.strip():
        raise ValueError("Please enter a customer requirement.")

    result_df = df.copy()

    requirement_text = requirement.lower()

    # -----------------------------------------------------
    # 2. DETECT DATASET COLUMNS
    # -----------------------------------------------------

    mapping = map_dataset_columns(result_df)

    sales_col = mapping.get("sales") or find_column(
        result_df,
        ["Sales", "Revenue", "Total Sales", "Amount"]
    )

    profit_col = mapping.get("profit") or find_column(
        result_df,
        ["Profit", "Net Profit", "Gross Profit"]
    )

    cost_col = mapping.get("cost") or find_column(
        result_df,
        ["Cost", "Total Cost", "Expense"]
    )

    quantity_col = mapping.get("quantity") or find_column(
        result_df,
        ["Quantity", "Qty", "Units"]
    )

    customer_col = mapping.get("customer") or find_column(
        result_df,
        ["Customer ID", "Customer Name", "Customer"]
    )

    date_col = mapping.get("date") or find_column(
        result_df,
        ["Order Date", "Date", "Transaction Date"]
    )

    unit_price_col = find_column(
        result_df,
        ["Unit Price", "Price", "Selling Price"]
    )

    # -----------------------------------------------------
    # 3. REQUIREMENT DETECTION
    # -----------------------------------------------------

    wants_monthly_sales = any(
        word in requirement_text
        for word in ["monthly", "month-wise", "monthly sales"]
    )

    wants_top_customers = any(
        word in requirement_text
        for word in ["top customer", "top 10 customer",
                     "top customers", "best customers"]
    )

    wants_profit_margin = any(
        word in requirement_text
        for word in ["profit margin", "margin percentage"]
    )

    wants_sales = any(
        word in requirement_text
        for word in ["sales", "revenue"]
    )

    # -----------------------------------------------------
    # 4. PREPARE NUMERIC COLUMNS
    # -----------------------------------------------------

    if sales_col:
        result_df[sales_col] = to_numeric_series(
            result_df[sales_col]
        )

    if profit_col:
        result_df[profit_col] = to_numeric_series(
            result_df[profit_col]
        )

    if cost_col:
        result_df[cost_col] = to_numeric_series(
            result_df[cost_col]
        )

    if quantity_col:
        result_df[quantity_col] = to_numeric_series(
            result_df[quantity_col]
        )

    if unit_price_col:
        result_df[unit_price_col] = to_numeric_series(
            result_df[unit_price_col]
        )

    executed_formulas = []
    missing_requirements = []
    metrics = {}

    # -----------------------------------------------------
    # 5. CALCULATE SALES IF REQUIRED
    # -----------------------------------------------------

    if sales_col is None and quantity_col and unit_price_col:
        result_df["Calculated Sales"] = (
            result_df[quantity_col] * result_df[unit_price_col]
        )

        sales_col = "Calculated Sales"
        mapping["sales"] = sales_col

        executed_formulas.append(
            "Calculated Sales = Quantity × Unit Price"
        )

    if sales_col:
        metrics["total_sales"] = round(
            result_df[sales_col].sum(), 2
        )

        metrics["average_sales"] = round(
            result_df[sales_col].mean(), 2
        )

        if "Calculated Sales" not in executed_formulas:
            if wants_sales:
                executed_formulas.append(
                    "Total Sales and Average Sales calculated"
                )

    elif wants_sales or wants_monthly_sales or wants_profit_margin:
        missing_requirements.append(
            "Sales column not found."
        )

    # -----------------------------------------------------
    # 6. CALCULATE PROFIT
    # -----------------------------------------------------

    if profit_col is None and sales_col and cost_col:
        result_df["Calculated Profit"] = (
            result_df[sales_col] - result_df[cost_col]
        )

        profit_col = "Calculated Profit"
        mapping["profit"] = profit_col

        executed_formulas.append(
            "Calculated Profit = Sales - Cost"
        )

    if profit_col:
        metrics["total_profit"] = round(
            result_df[profit_col].sum(), 2
        )

    # -----------------------------------------------------
    # 7. CALCULATE PROFIT MARGIN
    # -----------------------------------------------------

    if wants_profit_margin:

        if sales_col and profit_col:

            result_df["Profit Margin (%)"] = (
                result_df[profit_col]
                .div(result_df[sales_col].replace(0, pd.NA))
                * 100
            ).fillna(0).round(2)

            total_sales = result_df[sales_col].sum()
            total_profit = result_df[profit_col].sum()

            metrics["profit_margin"] = (
                round((total_profit / total_sales) * 100, 2)
                if total_sales != 0 else 0
            )

            executed_formulas.append(
                "Profit Margin (%) = Profit / Sales × 100"
            )

        else:
            missing_requirements.append(
                "Profit Margin requires both Sales and Profit columns."
            )

    # -----------------------------------------------------
    # 8. MONTHLY SALES ANALYSIS
    # -----------------------------------------------------

    monthly_sales = pd.DataFrame()

    if wants_monthly_sales:

        if date_col and sales_col:

            result_df[date_col] = pd.to_datetime(
                result_df[date_col],
                errors="coerce"
            )

            valid_dates = result_df.dropna(subset=[date_col]).copy()

            valid_dates["Month"] = (
                valid_dates[date_col].dt.to_period("M").astype(str)
            )

            monthly_sales = (
                valid_dates.groupby("Month", as_index=False)[sales_col]
                .sum()
                .rename(columns={sales_col: "Monthly Sales"})
            )

            executed_formulas.append(
                "Monthly Sales grouped by Order Date"
            )

        else:
            missing_requirements.append(
                "Monthly Sales requires Date and Sales columns."
            )

    # -----------------------------------------------------
    # 9. TOP CUSTOMERS ANALYSIS
    # -----------------------------------------------------

    top_customers = pd.DataFrame()

    if wants_top_customers:

        if customer_col and sales_col:

            top_customers = (
                result_df.groupby(customer_col, dropna=False)[sales_col]
                .sum()
                .reset_index()
                .sort_values(sales_col, ascending=False)
                .head(10)
                .rename(columns={sales_col: "Total Sales"})
            )

            executed_formulas.append(
                "Top 10 Customers ranked by Total Sales"
            )

        else:
            missing_requirements.append(
                "Top Customers requires Customer and Sales columns."
            )

    # -----------------------------------------------------
    # 10. RETURN RESULTS
    # -----------------------------------------------------

    return {
        "dataframe": result_df,
        "mapping": mapping,
        "metrics": metrics,
        "monthly_sales": monthly_sales,
        "top_customers": top_customers,
        "executed_formulas": executed_formulas,
        "missing_requirements": missing_requirements
    }
