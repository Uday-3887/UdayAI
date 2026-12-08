
import pandas as pd


def validate_dataset(
    df,
    required_columns=None,
    numeric_columns=None,
    non_negative_columns=None,
    positive_columns=None
):
    """
    Validate dataset and generate a data quality report.

    This function does not modify the original dataset.
    """

    # 1. Basic validation
    if df is None:
        raise ValueError("Dataset cannot be None.")

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    if df.empty:
        raise ValueError("Dataset is empty.")

    # 2. Default validation rules
    required_columns = required_columns or []

    numeric_columns = numeric_columns or [
        "Sales", "Profit", "Quantity",
        "Unit Price", "Cost", "Revenue"
    ]

    non_negative_columns = non_negative_columns or [
        "Sales", "Profit", "Quantity",
        "Unit Price", "Cost", "Revenue"
    ]

    positive_columns = positive_columns or []

    # Case-insensitive column matching
    column_lookup = {
        str(col).strip().casefold(): col
        for col in df.columns
    }

    def find_column(name):
        return column_lookup.get(str(name).strip().casefold())

    # 3. Basic dataset information
    total_rows = len(df)
    total_columns = len(df.columns)
    total_cells = total_rows * total_columns

    # 4. Missing value detection
    missing_values = {
        str(col): int(count)
        for col, count in df.isna().sum().items()
        if count > 0
    }

    total_missing = sum(missing_values.values())

    # 5. Duplicate detection
    duplicate_rows = int(df.duplicated().sum())

    # 6. Required column validation
    missing_required_columns = [
        col for col in required_columns
        if find_column(col) is None
    ]

    # 7. Numeric data validation
    invalid_numeric_values = {}
    negative_values = {}
    zero_values = {}

    for column_name in numeric_columns:

        actual_column = find_column(column_name)

        if actual_column is None:
            continue

        original = df[actual_column]

        converted = pd.to_numeric(
            original,
            errors="coerce"
        )

        # Non-empty values that cannot become numbers
        invalid_mask = original.notna() & converted.isna()

        invalid_count = int(invalid_mask.sum())

        if invalid_count > 0:
            invalid_numeric_values[str(actual_column)] = invalid_count

        # Negative value detection
        if actual_column in [
            find_column(col) for col in non_negative_columns
        ]:
            negative_count = int((converted < 0).sum())

            if negative_count > 0:
                negative_values[str(actual_column)] = negative_count

        # Zero value detection for positive-only columns
        if actual_column in [
            find_column(col) for col in positive_columns
        ]:
            zero_count = int((converted == 0).sum())

            if zero_count > 0:
                zero_values[str(actual_column)] = zero_count

    # 8. Calculate quality score
    missing_rate = total_missing / total_cells if total_cells else 0

    duplicate_rate = duplicate_rows / total_rows

    invalid_count = sum(invalid_numeric_values.values())
    invalid_rate = invalid_count / total_cells if total_cells else 0

    negative_count = sum(negative_values.values())
    zero_count = sum(zero_values.values())

    business_issue_rate = (
        negative_count + zero_count
    ) / total_cells if total_cells else 0

    missing_column_penalty = (
        len(missing_required_columns) / len(required_columns)
        if required_columns else 0
    )

    quality_score = 100 - (
        missing_rate * 40
        + duplicate_rate * 25
        + invalid_rate * 20
        + business_issue_rate * 10
        + missing_column_penalty * 5
    )

    quality_score = round(max(0, min(100, quality_score)), 2)

    # 9. Final validation report
    report = {
        "total_rows": total_rows,
        "total_columns": total_columns,
        "total_cells": total_cells,
        "missing_values": missing_values,
        "total_missing": total_missing,
        "duplicate_rows": duplicate_rows,
        "missing_required_columns": missing_required_columns,
        "invalid_numeric_values": invalid_numeric_values,
        "negative_values": negative_values,
        "zero_values": zero_values,
        "data_quality_score": quality_score
    }

    return report
