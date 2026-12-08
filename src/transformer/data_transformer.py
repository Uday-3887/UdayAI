
import pandas as pd


def transform_dataset(df):

    if df is None:
        raise ValueError("Dataset is not available.")

    if df.empty:
        raise ValueError("Dataset is empty.")

    transformed_df = df.copy()

    created_columns = []
    skipped_columns = []

    # Smart column detection
    existing_columns = {
        str(col).strip().casefold(): col
        for col in transformed_df.columns
    }

    # 1. Profit Margin
    target = "Profit Margin (%)"

    if target.casefold() not in existing_columns:

        if "Sales" in transformed_df.columns and "Profit" in transformed_df.columns:

            sales = pd.to_numeric(transformed_df["Sales"], errors="coerce")
            profit = pd.to_numeric(transformed_df["Profit"], errors="coerce")

            margin = (profit / sales.replace(0, pd.NA)) * 100

            transformed_df[target] = margin.fillna(0)

            created_columns.append(target)

        else:
            skipped_columns.append(
                f"{target} - Sales or Profit column missing"
            )

    else:
        skipped_columns.append(target)

    # 2. Sales Category
    target = "Sales Category"

    if target.casefold() not in existing_columns:

        if "Sales" in transformed_df.columns:

            sales = pd.to_numeric(transformed_df["Sales"], errors="coerce")

            transformed_df[target] = sales.apply(
                lambda x:
                "High Sales" if x >= 30000 else
                "Medium Sales" if x >= 10000 else
                "Low Sales" if pd.notna(x) else
                "Unknown"
            )

            created_columns.append(target)

        else:
            skipped_columns.append(
                f"{target} - Sales column missing"
            )

    else:
        skipped_columns.append(target)

    # 3. Profit Category
    target = "Profit Category"

    if target.casefold() not in existing_columns:

        if "Profit" in transformed_df.columns:

            profit = pd.to_numeric(transformed_df["Profit"], errors="coerce")

            transformed_df[target] = profit.apply(
                lambda x:
                "High Profit" if x >= 5000 else
                "Medium Profit" if x >= 2000 else
                "Low Profit" if pd.notna(x) else
                "Unknown"
            )

            created_columns.append(target)

        else:
            skipped_columns.append(
                f"{target} - Profit column missing"
            )

    else:
        skipped_columns.append(target)

    report = {
        "created_columns": created_columns,
        "skipped_columns": skipped_columns,
        "total_created": len(created_columns),
        "total_skipped": len(skipped_columns)
    }

    return transformed_df, report
