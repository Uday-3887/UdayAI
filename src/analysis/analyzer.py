
import pandas as pd
import numpy as np


# 1. Dataset Summary
def generate_data_summary(df):

    summary = {
        "total_rows": len(df),
        "total_columns": len(df.columns),
        "duplicate_rows": int(df.duplicated().sum()),
        "numerical_columns": len(
            df.select_dtypes(include=np.number).columns
        ),
        "categorical_columns": len(
            df.select_dtypes(
                include=["object", "category"]
            ).columns
        ),
        "missing_values": int(
            df.isnull().sum().sum()
        )
    }

    return summary


# 2. Numerical Analysis
def numerical_analysis(df):

    numeric_df = df.select_dtypes(
        include=np.number
    )

    if numeric_df.empty:
        return pd.DataFrame()

    return numeric_df.describe().round(2)


# 3. Correlation Analysis
def correlation_analysis(df):

    numeric_df = df.select_dtypes(
        include=np.number
    )

    if numeric_df.shape[1] < 2:
        return pd.DataFrame()

    return numeric_df.corr().round(2)


# 4. Categorical Analysis
def categorical_analysis(df):

    categorical_df = df.select_dtypes(
        include=["object", "category"]
    )

    results = {}

    for column in categorical_df.columns:

        results[column] = (
            categorical_df[column]
            .value_counts()
            .head(10)
        )

    return results


# 5. Outlier Detection
def detect_outliers(df):

    numeric_df = df.select_dtypes(
        include=np.number
    )

    outlier_results = {}

    for column in numeric_df.columns:

        series = numeric_df[column].dropna()

        if series.empty:
            outlier_results[column] = 0
            continue

        q1 = series.quantile(0.25)
        q3 = series.quantile(0.75)

        iqr = q3 - q1

        lower_limit = q1 - (1.5 * iqr)
        upper_limit = q3 + (1.5 * iqr)

        outliers = (
            (series < lower_limit) |
            (series > upper_limit)
        )

        outlier_results[column] = int(
            outliers.sum()
        )

    return outlier_results
