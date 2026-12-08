
import pandas as pd
import sys
from pathlib import Path

# Import from MAIN ENGINE, not from test file
PROJECT_ROOT = Path(__file__).resolve().parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.requirement_engine.requirement_analyzer import analyze_requirements


def test_customer_requirements():

    print("\nTEST 1: Multiple Customer Requirements")

    data = {
        "Date": ["2026-01-01", "2026-02-01", "2026-03-01"],
        "Customer ID": ["C101", "C102", "C103"],
        "Product": ["Laptop", "Mobile", "Keyboard"],
        "Sales": [50000, 30000, 5000],
        "Profit": [10000, 6000, 1000],
        "Revenue": [50000, 30000, 5000]
    }

    df = pd.DataFrame(data)

    requirement = "Analyze monthly sales and top 2 customers"

    report = analyze_requirements(df, requirement)

    assert report["total_tasks"] == 2
    assert report["ready_tasks"] == 2
    assert report["overall_status"] == "ready"

    top_customer_task = next(
        task for task in report["detected_tasks"]
        if task["requirement_id"] == "top_customers"
    )

    assert top_customer_task["top_n"] == 2

    print("Detected tasks:", report["detected_tasks"])
    print("TEST 1 PASSED!")


def test_missing_columns():

    print("\nTEST 2: Missing Required Columns")

    df = pd.DataFrame({
        "Customer ID": ["C101", "C102"],
        "Sales": [1000, 2000]
    })

    report = analyze_requirements(df, "Analyze monthly sales")

    assert report["overall_status"] == "needs_attention"
    assert "Date" in report["missing_columns"]

    print("Missing columns:", report["missing_columns"])
    print("TEST 2 PASSED!")


def test_invalid_requirement():

    print("\nTEST 3: Unsupported Requirement")

    df = pd.DataFrame({
        "Sales": [1000, 2000]
    })

    try:
        analyze_requirements(df, "Analyze employee attendance")

    except ValueError as error:
        assert "Requirement not recognized" in str(error)
        print("Correct error:", error)

    else:
        raise AssertionError("Expected ValueError was not raised.")

    print("TEST 3 PASSED!")


def test_empty_requirement():

    print("\nTEST 4: Empty Customer Requirement")

    df = pd.DataFrame({
        "Sales": [1000, 2000]
    })

    try:
        analyze_requirements(df, "   ")

    except ValueError as error:
        assert "cannot be empty" in str(error)
        print("Correct error:", error)

    else:
        raise AssertionError("Expected ValueError was not raised.")

    print("TEST 4 PASSED!")


def test_column_aliases_and_missing_values():
    df = pd.DataFrame({
        "Order Date": ["2026-01-01", "2026-02-01"],
        "Total Sales": [1000, None]
    })

    report = analyze_requirements(
        df,
        "Analyze monthly sales and find missing values"
    )

    monthly_sales = next(
        task for task in report["detected_tasks"]
        if task["requirement_id"] == "monthly_sales"
    )
    missing_values = next(
        task for task in report["detected_tasks"]
        if task["requirement_id"] == "missing_values"
    )

    assert monthly_sales["status"] == "ready"
    assert monthly_sales["column_mapping"] == {
        "Date": "Order Date",
        "Sales": "Total Sales"
    }
    assert missing_values["missing_value_counts"] == {"Total Sales": 1}


if __name__ == "__main__":

    print("\n===== UDAY AI REQUIREMENT ENGINE TESTING =====")

    test_customer_requirements()
    test_missing_columns()
    test_invalid_requirement()
    test_empty_requirement()
    test_column_aliases_and_missing_values()

    print("\nALL REQUIREMENT ENGINE TESTS PASSED!")
