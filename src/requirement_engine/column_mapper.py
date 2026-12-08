
import re
import pandas as pd


# =====================================================
# UDAY AI - AUTOMATIC COLUMN MAPPING ENGINE
# =====================================================

COLUMN_KEYWORDS = {
    "sales": [
        "sales", "sale", "revenue", "amount",
        "total sales", "selling price", "order value"
    ],

    "profit": [
        "profit", "net profit", "gross profit",
        "earnings", "income"
    ],

    "cost": [
        "cost", "expense", "expenses",
        "purchase cost", "unit cost"
    ],

    "quantity": [
        "quantity", "qty", "units",
        "order quantity", "product quantity"
    ],

    "customer": [
        "customer", "customer id", "client",
        "client id", "buyer", "customer name"
    ],

    "date": [
        "date", "order date", "transaction date",
        "purchase date", "created date"
    ],

    "product": [
        "product", "product name", "item",
        "item name", "product id"
    ],

    "region": [
        "region", "city", "state",
        "country", "location", "area"
    ],

    "category": [
        "category", "product category",
        "segment", "sub category"
    ]
}


def normalize_column_name(column):
    """Normalize column names for matching."""
    column = str(column).lower().strip()
    column = re.sub(r"[_\-]+", " ", column)
    column = re.sub(r"[^a-z0-9 ]", "", column)
    return " ".join(column.split())


def map_dataset_columns(df):
    """
    Automatically identify important dataset columns.

    Args:
        df (pd.DataFrame): Input dataset

    Returns:
        dict: Detected column mappings
    """

    if df is None:
        raise ValueError("Dataset is None.")

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    if df.empty:
        raise ValueError("Dataset is empty.")

    mapping = {}

    normalized_columns = {
        column: normalize_column_name(column)
        for column in df.columns
    }

    for field, keywords in COLUMN_KEYWORDS.items():

        best_match = None
        best_score = 0

        for original_column, normalized_name in normalized_columns.items():

            for keyword in keywords:

                normalized_keyword = normalize_column_name(keyword)

                score = 0

                if normalized_name == normalized_keyword:
                    score = 100

                elif normalized_name in normalized_keyword:
                    score = 80

                elif normalized_keyword in normalized_name:
                    score = 70

                if score > best_score:
                    best_score = score
                    best_match = original_column

        mapping[field] = best_match if best_score >= 70 else None

    return mapping


def map_requirement_columns(df, requirement):
    """
    Map columns based on requested business analysis.

    Args:
        df: Dataset
        requirement: Customer requirement text

    Returns:
        dict: Relevant detected columns
    """

    if not isinstance(requirement, str) or not requirement.strip():
        raise ValueError("Please provide a valid customer requirement.")

    all_mappings = map_dataset_columns(df)

    requirement_lower = requirement.lower()

    requirement_keywords = {
        "sales": ["sales", "revenue", "monthly sales"],
        "profit": ["profit", "profit margin"],
        "cost": ["cost", "expense"],
        "quantity": ["quantity", "units", "qty"],
        "customer": ["customer", "top customers", "clients"],
        "date": ["monthly", "daily", "weekly", "date", "trend"],
        "product": ["product", "item"],
        "region": ["region", "city", "state", "country"],
        "category": ["category", "segment"]
    }

    selected_mappings = {}

    for field, keywords in requirement_keywords.items():

        if any(keyword in requirement_lower for keyword in keywords):
            selected_mappings[field] = all_mappings.get(field)

    return selected_mappings


def validate_column_mapping(df, mapping):
    """Validate detected columns against the dataset."""

    validation = {}

    for field, column in mapping.items():

        validation[field] = {
            "column": column,
            "found": column in df.columns if column is not None else False
        }

    return validation
