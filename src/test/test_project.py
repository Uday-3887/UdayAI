
import sys
import inspect
import importlib
import traceback
from pathlib import Path

import pandas as pd

# Project root
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

passed = 0
failed = 0


def test(name, function):
    global passed, failed

    print(f"\nTEST: {name}")

    try:
        function()
        print("PASS")
        passed += 1

    except Exception as error:
        print("FAIL")
        print(f"Error: {error}")
        traceback.print_exc()
        failed += 1


# -----------------------------------
# 1. IMPORT TESTS
# -----------------------------------

def test_cleaner_import():
    module = importlib.import_module(
        "src.data_cleaner.cleaner"
    )
    assert hasattr(module, "clean_dataset")


def test_analyzer_import():
    module = importlib.import_module(
        "src.analysis.analyzer"
    )
    assert hasattr(module, "generate_data_summary")


def test_visualizer_import():
    importlib.import_module(
        "src.visualization.visualizer"
    )


def test_requirement_engine_import():
    importlib.import_module(
        "src.requirement_engine.requirement_analyzer"
    )


def test_customer_analysis_import():
    importlib.import_module(
        "src.analysis.customer_sales_analysis"
    )


def test_pdf_generator_import():
    importlib.import_module(
        "src.report_engine.pdf_generator"
    )


# -----------------------------------
# 2. DATA CLEANING TEST
# -----------------------------------

def test_clean_dataset():
    from src.data_cleaner.cleaner import clean_dataset

    df = pd.DataFrame({
        "Customer": ["A", "B", "C", "D"],
        "Sales": [1000, 2000, None, 4000],
        "Profit": [100, 300, 200, None],
        "Quantity": [2, 4, 3, 5]
    })

    signature = inspect.signature(clean_dataset)

    available_args = {
        "missing_strategy": "keep",
        "remove_duplicates": False,
        "remove_empty_columns": False
    }

    kwargs = {
        key: value
        for key, value in available_args.items()
        if key in signature.parameters
    }

    cleaned_df = clean_dataset(
        df.copy(),
        **kwargs
    )

    assert isinstance(cleaned_df, pd.DataFrame)
    assert len(cleaned_df.columns) > 0


# -----------------------------------
# 3. DATA SUMMARY TEST
# -----------------------------------

def test_data_summary():
    from src.analysis.analyzer import generate_data_summary

    df = pd.DataFrame({
        "Sales": [1000, 2000, 3000],
        "Profit": [100, 200, 500]
    })

    result = generate_data_summary(df)

    assert result is not None


# -----------------------------------
# 4. DATA QUALITY TEST
# -----------------------------------

def test_data_quality_functions():
    from src.data_cleaner.cleaner import (
        get_missing_summary,
        get_duplicate_count,
        calculate_quality_score
    )

    df = pd.DataFrame({
        "Name": ["A", "B", "C"],
        "Sales": [100, None, 300]
    })

    assert get_missing_summary(df) is not None
    assert get_duplicate_count(df) is not None
    assert calculate_quality_score(df) is not None


# -----------------------------------
# 5. APP SYNTAX TEST
# -----------------------------------

def test_app_syntax():
    import py_compile

    app_path = ROOT / "app.py"

    assert app_path.exists(), "app.py not found"

    py_compile.compile(
        str(app_path),
        doraise=True
    )


# -----------------------------------
# RUN ALL TESTS
# -----------------------------------

if __name__ == "__main__":

    print("=" * 50)
    print("       UDAY AI PROJECT TESTING")
    print("=" * 50)

    test("Cleaner Module Import", test_cleaner_import)
    test("Analyzer Module Import", test_analyzer_import)
    test("Visualizer Module Import", test_visualizer_import)
    test("Requirement Engine Import", test_requirement_engine_import)
    test("Customer Analysis Import", test_customer_analysis_import)
    test("PDF Generator Import", test_pdf_generator_import)

    test("Data Cleaning", test_clean_dataset)
    test("Data Summary", test_data_summary)
    test("Data Quality Functions", test_data_quality_functions)

    test("Streamlit App Syntax", test_app_syntax)

    print("\n" + "=" * 50)
    print("             TEST SUMMARY")
    print("=" * 50)

    print(f"PASSED: {passed}")
    print(f"FAILED: {failed}")
    print(f"TOTAL : {passed + failed}")

    if failed == 0:
        print("\nALL TESTS PASSED!")
    else:
        print("\nSOME TESTS FAILED. CHECK ERRORS ABOVE.")
