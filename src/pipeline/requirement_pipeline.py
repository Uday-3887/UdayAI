
from src.profiling.data_profiler import profile_dataset
from src.validator.data_validator import validate_dataset
from src.data_cleaner.cleaner import clean_dataset
from src.transformer.data_transformer import transform_dataset

from src.formula_engine.formula_engine import (
    suggest_formulas,
    apply_approved_formulas
)

from src.requirement_engine.requirement_analzyer import (
    analyze_requirements
)


# =========================================================
# 1. EXISTING GENERAL DATA PIPELINE
# =========================================================

def run_pipeline(
    df,
    approved_formula_ids=None,
    formula_mode="automatic",
    instruction=None
):
    if df is None:
        raise ValueError("Dataset cannot be None.")

    if df.empty:
        raise ValueError("Dataset is empty.")

    profiling_report = profile_dataset(df)

    validation_report = validate_dataset(df)

    cleaned_df, cleaning_report = clean_dataset(df)

    post_validation_report = validate_dataset(cleaned_df)

    transformed_df, transformation_report = transform_dataset(
        cleaned_df
    )

    formula_suggestions = suggest_formulas(
        transformed_df,
        mode=formula_mode,
        instruction=instruction
    )

    if approved_formula_ids is None:
        approved_formula_ids = []

    final_df, formula_report = apply_approved_formulas(
        transformed_df,
        approved_formula_ids
    )

    pipeline_report = {
        "profiling": profiling_report,
        "validation": validation_report,
        "cleaning": cleaning_report,
        "transformation": transformation_report,
        "formula_suggestions": formula_suggestions,
        "formula_execution": formula_report,
        "post_cleaning_validation": post_validation_report
    }

    return final_df, pipeline_report


# =========================================================
# 2. PREPARE CUSTOMER REQUIREMENT PIPELINE
# =========================================================

def prepare_requirement_pipeline(df, requirement):

    if df is None:
        raise ValueError("Dataset cannot be None.")

    if df.empty:
        raise ValueError("Dataset is empty.")

    if not requirement or not requirement.strip():
        raise ValueError("Please enter customer requirements.")

    # Analyze customer requirements
    requirement_result = analyze_requirements(
        df,
        requirement
    )

    # Detect only the formulas relevant to the requirement
    formula_instruction = requirement

    formula_suggestions = suggest_formulas(
        df,
        mode="user",
        instruction=formula_instruction
    )

    prepared = {
        "requirement": requirement,
        "requirement_result": requirement_result,
        "formula_suggestions": formula_suggestions
    }

    return prepared


# =========================================================
# 3. EXECUTE CUSTOMER REQUIREMENT PIPELINE
# =========================================================

def execute_requirement_pipeline(
    df,
    prepared,
    approved_formula_ids=None
):

    if df is None or df.empty:
        raise ValueError("Valid dataset is required.")

    if not isinstance(prepared, dict):
        raise ValueError("Invalid prepared requirement data.")

    if approved_formula_ids is None:
        approved_formula_ids = []

    requirement_result = prepared.get("requirement_result")

    if not requirement_result:
        raise ValueError("Requirement analysis is missing.")

    if requirement_result["overall_status"] != "ready":
        raise ValueError(
            "Some requirements need attention. "
            "Please resolve missing columns first."
        )

    # Clean dataset
    cleaned_df, cleaning_report = clean_dataset(df)

    # Transform dataset
    transformed_df, transformation_report = transform_dataset(
        cleaned_df
    )

    # Execute approved formulas
    final_df, formula_report = apply_approved_formulas(
        transformed_df,
        approved_formula_ids
    )

    execution_report = {
        "requirement_result": requirement_result,
        "cleaning": cleaning_report,
        "transformation": transformation_report,
        "formula_execution": formula_report,
        "approved_formula_ids": approved_formula_ids,
        "status": "completed"
    }

    return {
        "execution_report": execution_report,
        "data": final_df,
        "total_columns": len(final_df.columns),
        "total_rows": len(final_df)
    }
