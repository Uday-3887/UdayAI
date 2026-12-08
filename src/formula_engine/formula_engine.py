
import re
import pandas as pd


# =========================================================
# UDAY AI - AUTOMATIC FORMULA ENGINE
# =========================================================

COLUMN_ALIASES = {
    "sales": [
        "sales", "total sales", "revenue",
        "sales amount", "amount", "net sales"
    ],
    "profit": [
        "profit", "total profit", "net profit",
        "profit amount"
    ],
    "quantity": [
        "quantity", "qty", "units sold",
        "order quantity"
    ],
    "unit_price": [
        "unit price", "price", "selling price",
        "unit_cost_price", "rate"
    ],
    "cost": [
        "cost", "total cost", "cost price",
        "cogs", "expense"
    ],
    "discount": [
        "discount", "discount percent",
        "discount percentage"
    ],
    "order_id": [
        "order id", "order_id", "invoice id",
        "transaction id"
    ],
}


def normalize_name(name):
    """Normalize column names for matching."""
    return re.sub(r"[^a-z0-9]+", " ", str(name).lower()).strip()


def find_column(df, alias_key):
    """Find a dataset column using known aliases."""
    aliases = COLUMN_ALIASES.get(alias_key, [])
    normalized_columns = {
        normalize_name(col): col for col in df.columns
    }

    for alias in aliases:
        key = normalize_name(alias)
        if key in normalized_columns:
            return normalized_columns[key]

    return None


def contains_any(text, keywords):
    text = normalize_name(text)
    return any(normalize_name(word) in text for word in keywords)


def suggest_formulas(df, requirement=""):
    """
    Detect formulas requested by the customer.
    Returns formula suggestions with readiness information.
    """
    if df is None or not isinstance(df, pd.DataFrame):
        return []

    requirement_text = str(requirement).lower()
    suggestions = []

    sales_col = find_column(df, "sales")
    profit_col = find_column(df, "profit")
    quantity_col = find_column(df, "quantity")
    price_col = find_column(df, "unit_price")
    cost_col = find_column(df, "cost")
    discount_col = find_column(df, "discount")

    # 1. Total Sales
    wants_sales = contains_any(
        requirement_text,
        ["total sales", "calculate sales", "calculate revenue",
         "sales amount", "generate sales"]
    )

    if wants_sales:
        if sales_col:
            suggestions.append({
                "formula_id": "total_sales",
                "name": "Total Sales",
                "output_column": "Total Sales",
                "required_columns": [sales_col],
                "ready": True,
                "reason": "Existing sales column found."
            })
        elif quantity_col and price_col:
            suggestions.append({
                "formula_id": "total_sales",
                "name": "Total Sales",
                "output_column": "Total Sales",
                "required_columns": [quantity_col, price_col],
                "ready": True,
                "reason": "Quantity and unit price columns found."
            })
        else:
            suggestions.append({
                "formula_id": "total_sales",
                "name": "Total Sales",
                "output_column": "Total Sales",
                "required_columns": [],
                "ready": False,
                "reason": "Sales or Quantity + Unit Price columns are required."
            })

    # 2. Profit Margin
    wants_margin = contains_any(
        requirement_text,
        ["profit margin", "margin percentage",
         "calculate margin", "profitability"]
    )

    if wants_margin:
        ready = bool(sales_col and profit_col)
        suggestions.append({
            "formula_id": "profit_margin",
            "name": "Profit Margin (%)",
            "output_column": "Profit Margin (%)",
            "required_columns": (
                [profit_col, sales_col] if ready else []
            ),
            "ready": ready,
            "reason": (
                "Profit and Sales columns found."
                if ready else
                "Both Profit and Sales columns are required."
            )
        })

    # 3. Total Profit
    wants_profit = contains_any(
        requirement_text,
        ["total profit", "calculate profit",
         "net profit", "profit amount"]
    )

    if wants_profit:
        ready = bool(profit_col or (sales_col and cost_col))
        suggestions.append({
            "formula_id": "total_profit",
            "name": "Total Profit",
            "output_column": "Total Profit",
            "required_columns": (
                [profit_col] if profit_col
                else [sales_col, cost_col] if ready else []
            ),
            "ready": ready,
            "reason": (
                "Profit column found."
                if profit_col else
                "Sales and Cost columns found."
                if ready else
                "Profit or Sales + Cost columns are required."
            )
        })

    # 4. Discount Amount
    wants_discount = contains_any(
        requirement_text,
        ["discount amount", "calculate discount"]
    )

    if wants_discount:
        ready = bool(sales_col and discount_col)
        suggestions.append({
            "formula_id": "discount_amount",
            "name": "Discount Amount",
            "output_column": "Discount Amount",
            "required_columns": (
                [sales_col, discount_col] if ready else []
            ),
            "ready": ready,
            "reason": (
                "Sales and Discount columns found."
                if ready else
                "Sales and Discount columns are required."
            )
        })

    # 5. Net Sales
    wants_net_sales = contains_any(
        requirement_text,
        ["net sales", "sales after discount"]
    )

    if wants_net_sales:
        ready = bool(sales_col and discount_col)
        suggestions.append({
            "formula_id": "net_sales",
            "name": "Net Sales",
            "output_column": "Net Sales",
            "required_columns": (
                [sales_col, discount_col] if ready else []
            ),
            "ready": ready,
            "reason": (
                "Sales and Discount columns found."
                if ready else
                "Sales and Discount columns are required."
            )
        })

    return suggestions


def apply_formulas(df, formulas):
    """
    Apply detected formulas safely.
    Returns a new DataFrame and execution log.
    """
    if df is None or not isinstance(df, pd.DataFrame):
        raise ValueError("A valid pandas DataFrame is required.")

    result_df = df.copy()
    execution_log = []

    for formula in formulas:
        formula_id = formula.get("formula_id")
        output = formula.get("output_column")

        if not formula.get("ready"):
            execution_log.append({
                "formula": formula.get("name"),
                "status": "skipped",
                "message": formula.get("reason")
            })
            continue

        try:
            if output in result_df.columns:
                execution_log.append({
                    "formula": formula.get("name"),
                    "status": "already_exists",
                    "message": f"{output} already exists."
                })
                continue

            sales_col = find_column(result_df, "sales")
            profit_col = find_column(result_df, "profit")
            quantity_col = find_column(result_df, "quantity")
            price_col = find_column(result_df, "unit_price")
            cost_col = find_column(result_df, "cost")
            discount_col = find_column(result_df, "discount")

            if formula_id == "total_sales":
                if sales_col:
                    result_df[output] = pd.to_numeric(
                        result_df[sales_col], errors="coerce"
                    )
                else:
                    result_df[output] = (
                        pd.to_numeric(result_df[quantity_col], errors="coerce")
                        * pd.to_numeric(result_df[price_col], errors="coerce")
                    )

            elif formula_id == "profit_margin":
                sales = pd.to_numeric(
                    result_df[sales_col], errors="coerce"
                )
                profit = pd.to_numeric(
                    result_df[profit_col], errors="coerce"
                )

                result_df[output] = (
                    profit.div(sales.where(sales != 0)) * 100
                )

            elif formula_id == "total_profit":
                if profit_col:
                    result_df[output] = pd.to_numeric(
                        result_df[profit_col], errors="coerce"
                    )
                else:
                    sales = pd.to_numeric(
                        result_df[sales_col], errors="coerce"
                    )
                    cost = pd.to_numeric(
                        result_df[cost_col], errors="coerce"
                    )
                    result_df[output] = sales - cost

            elif formula_id == "discount_amount":
                sales = pd.to_numeric(
                    result_df[sales_col], errors="coerce"
                )
                discount = pd.to_numeric(
                    result_df[discount_col], errors="coerce"
                )
                result_df[output] = sales * discount / 100

            elif formula_id == "net_sales":
                sales = pd.to_numeric(
                    result_df[sales_col], errors="coerce"
                )
                discount = pd.to_numeric(
                    result_df[discount_col], errors="coerce"
                )
                discount_amount = sales * discount / 100
                result_df[output] = sales - discount_amount

            else:
                raise ValueError("Unknown formula.")

            execution_log.append({
                "formula": formula.get("name"),
                "status": "success",
                "message": f"{output} created successfully."
            })

        except Exception as error:
            execution_log.append({
                "formula": formula.get("name"),
                "status": "error",
                "message": str(error)
            })

    return result_df, execution_log


def run_formula_engine(df, requirement=""):
    """
    Main entry point for UDAY AI.
    Detects, validates and applies requested formulas.
    """
    if df is None or not isinstance(df, pd.DataFrame):
        return {
            "status": "error",
            "data": df,
            "formulas": [],
            "execution_log": [],
            "created_columns": [],
            "message": "Invalid dataset."
        }

    formulas = suggest_formulas(df, requirement)
    result_df, execution_log = apply_formulas(df, formulas)

    created_columns = [
        item["formula"]
        for item in execution_log
        if item["status"] == "success"
    ]

    errors = [
        item for item in execution_log
        if item["status"] in ["error", "skipped"]
    ]

    return {
        "status": "completed",
        "data": result_df,
        "formulas": formulas,
        "execution_log": execution_log,
        "created_columns": created_columns,
        "message": (
            "Formula execution completed."
            if not errors else
            "Formula execution completed with some skipped or failed formulas."
        )
    }


# Compatibility helper for existing project imports
def suggest(df, requirement=""):
    return suggest_formulas(df, requirement)
