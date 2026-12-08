
import pandas as pd
import numpy as np


# ==========================================
# 1. MISSING VALUES SUMMARY
# ==========================================

def get_missing_summary(df):

    missing_count = df.isnull().sum()

    summary = pd.DataFrame({
        "Column": df.columns,
        "Missing Values": missing_count.values,
        "Missing Percentage": (
            missing_count.values / max(len(df), 1) * 100
        )
    })

    return summary[
        summary["Missing Values"] > 0
    ].reset_index(drop=True)


# ==========================================
# 2. DUPLICATE COUNT
# ==========================================

def get_duplicate_count(df):
    return int(df.duplicated().sum())


# ==========================================
# 3. DATA QUALITY SCORE
# ==========================================

def calculate_quality_score(df):

    if df.empty or df.size == 0:
        return 0.0

    total_cells = df.size
    missing_cells = int(df.isnull().sum().sum())
    duplicate_rows = get_duplicate_count(df)

    penalty = missing_cells + duplicate_rows

    score = ((total_cells - penalty) / total_cells) * 100

    return round(max(0, score), 2)


# ==========================================
# 4. CLEANING RECOMMENDATIONS
# ==========================================

def get_cleaning_recommendations(df):

    recommendations = []

    if not get_missing_summary(df).empty:
        recommendations.append(
            "Missing values detected. Apply suitable imputation."
        )

    duplicates = get_duplicate_count(df)

    if duplicates > 0:
        recommendations.append(
            f"{duplicates} duplicate rows detected. Remove duplicates."
        )

    empty_columns = df.columns[df.isnull().all()].tolist()

    if empty_columns:
        recommendations.append(
            f"Remove completely empty columns: {empty_columns}"
        )

    if not recommendations:
        recommendations.append(
            "Dataset quality looks good. No major cleaning required."
        )

    return recommendations


# ==========================================
# 5. DUPLICATE AND EMPTY COLUMN HANDLING
# ==========================================

def remove_duplicates(df):
    return df.drop_duplicates().copy()


def remove_empty_columns(df):
    return df.dropna(axis=1, how="all").copy()


# ==========================================
# 6. MISSING VALUE HANDLING
# ==========================================

def handle_missing_values(df, strategy="auto"):

    if df is None:
        raise ValueError("Input DataFrame cannot be None.")

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    cleaned_df = df.copy()

    strategy = str(strategy or "keep").strip().lower()

    aliases = {
        "fill": "auto",
        "automatic": "auto",
        "fill with mean": "mean",
        "fill with median": "median",
        "most frequent": "mode",
        "drop_rows": "drop",
        "drop rows": "drop",
        "keep missing": "keep",
        "none": "keep",
        "skip": "keep"
    }

    strategy = aliases.get(strategy, strategy)

    supported = ["auto", "mean", "median", "mode", "drop", "keep"]

    if strategy not in supported:
        raise ValueError(
            f"Unsupported strategy: {strategy}. "
            f"Choose from {supported}."
        )

    if strategy == "keep":
        return cleaned_df

    if strategy == "drop":
        return cleaned_df.dropna().copy()

    for column in cleaned_df.columns:

        if not cleaned_df[column].isnull().any():
            continue

        if pd.api.types.is_numeric_dtype(cleaned_df[column]):

            if strategy == "mean":
                fill_value = cleaned_df[column].mean()

            elif strategy == "median" or strategy == "auto":
                fill_value = cleaned_df[column].median()

            else:
                mode_values = cleaned_df[column].mode()
                fill_value = (
                    mode_values.iloc[0]
                    if not mode_values.empty else None
                )

        else:
            mode_values = cleaned_df[column].mode()
            fill_value = (
                mode_values.iloc[0]
                if not mode_values.empty else None
            )

        if fill_value is not None and pd.notna(fill_value):
            cleaned_df[column] = cleaned_df[column].fillna(fill_value)

    return cleaned_df.copy()


# ==========================================
# 7. MAIN CLEANING ENGINE
# ==========================================

def clean_dataset(
    df,
    missing_strategy="auto",
    remove_duplicates=True,
    remove_empty_columns=True
):

    if df is None:
        raise ValueError("Input DataFrame cannot be None.")

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    if df.empty:
        raise ValueError("Dataset is empty.")

    original_rows = len(df)
    original_columns = len(df.columns)

    original_missing = int(df.isnull().sum().sum())
    original_duplicates = get_duplicate_count(df)

    cleaned_df = df.copy()

    # Remove completely empty columns
    if remove_empty_columns:
        cleaned_df = remove_empty_columns_func(cleaned_df)

    # Handle missing values
    cleaned_df = handle_missing_values(
        cleaned_df,
        strategy=missing_strategy
    )

    # Remove duplicate records
    if remove_duplicates:
        cleaned_df = remove_duplicates_func(cleaned_df)

    # Generate report
    report = {
        "original_rows": original_rows,
        "final_rows": len(cleaned_df),
        "original_columns": original_columns,
        "final_columns": len(cleaned_df.columns),
        "missing_values_before": original_missing,
        "missing_values_after": int(
            cleaned_df.isnull().sum().sum()
        ),
        "duplicates_before": original_duplicates,
        "duplicates_after": get_duplicate_count(cleaned_df),
        "quality_score_before": calculate_quality_score(df),
        "quality_score_after": calculate_quality_score(cleaned_df),
        "missing_strategy": missing_strategy,
        "recommendations": get_cleaning_recommendations(df)
    }

    return cleaned_df, report


# Helper aliases
remove_duplicates_func = remove_duplicates
remove_empty_columns_func = remove_empty_columns
