
import pandas as pd


def profile_dataset(df):

    """
    Analyze dataset structure and quality.

    Returns:
        Dataset overview
        Column information
        Numeric statistics
        Categorical statistics
    """

    if df is None:
        raise ValueError("Dataset is not available.")

    if df.empty:
        raise ValueError("Dataset is empty.")

    # 1. BASIC DATASET INFORMATION

    total_rows = len(df)
    total_columns = len(df.columns)

    total_cells = total_rows * total_columns

    missing_cells = int(df.isna().sum().sum())

    duplicate_rows = int(df.duplicated().sum())

    missing_percentage = (
        (missing_cells / total_cells) * 100
        if total_cells else 0
    )

    overview = {
        "total_rows": total_rows,
        "total_columns": total_columns,
        "total_cells": total_cells,
        "missing_cells": missing_cells,
        "missing_percentage": round(missing_percentage, 2),
        "duplicate_rows": duplicate_rows
    }

    # 2. COLUMN PROFILING

    column_information = []

    for column in df.columns:

        series = df[column]

        column_information.append({

            "column_name": str(column),

            "data_type": str(series.dtype),

            "non_null_count": int(series.count()),

            "missing_count": int(series.isna().sum()),

            "missing_percentage": round(
                series.isna().mean() * 100, 2
            ),

            "unique_values": int(series.nunique()),

            "duplicate_values": int(
                series.duplicated().sum()
            )

        })

    column_df = pd.DataFrame(column_information)

    # 3. NUMERIC STATISTICS

    numeric_df = df.select_dtypes(
        include="number"
    )

    if not numeric_df.empty:

        numeric_summary = numeric_df.describe().T.reset_index()

        numeric_summary = numeric_summary.rename(
            columns={"index": "column_name"}
        )

    else:

        numeric_summary = pd.DataFrame()

    # 4. CATEGORICAL STATISTICS

    categorical_columns = df.select_dtypes(
        include=["object", "category", "string"]
    )

    categorical_information = []

    for column in categorical_columns.columns:

        top_values = (
            categorical_columns[column]
            .value_counts(dropna=True)
            .head(5)
            .to_dict()
        )

        categorical_information.append({

            "column_name": str(column),

            "unique_values": int(
                categorical_columns[column].nunique()
            ),

            "top_values": str(top_values)

        })

    categorical_df = pd.DataFrame(
        categorical_information
    )

    # 5. RETURN ALL RESULTS

    return {

        "overview": overview,

        "column_profile": column_df,

        "numeric_summary": numeric_summary,

        "categorical_summary": categorical_df

    }
