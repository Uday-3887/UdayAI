
import re
import pandas as pd


REQUIREMENT_RULES = {
    "monthly_sales": {
        "keywords": [
            "monthly sales",
            "sales by month",
            "month wise sales",
            "analyze monthly sales"
        ],
        "description": "Analyze sales month by month",
        "required_columns": ["Date", "Sales"]
    },

    "top_customers": {
        "keywords": [
            "top customers",
            "highest customers",
            "best customers"
        ],
        "description": "Identify customers with highest sales",
        "required_columns": ["Customer ID", "Sales"]
    },

    "total_revenue": {
        "keywords": [
            "total revenue",
            "calculate revenue",
            "revenue"
        ],
        "description": "Calculate total revenue",
        "required_columns": ["Revenue"]
    },

    "profit_margin": {
        "keywords": [
            "profit margin",
            "profit percentage",
            "margin"
        ],
        "description": "Calculate profit margin",
        "required_columns": ["Sales", "Profit"]
    },

    "top_products": {
        "keywords": [
            "top products",
            "best selling products",
            "top selling products"
        ],
        "description": "Identify best selling products",
        "required_columns": ["Product", "Sales"]
    }
}


def extract_top_n(requirement):
    match = re.search(
        r"\btop\s+(\d+)\b",
        requirement.lower()
    )

    return int(match.group(1)) if match else 10


def analyze_customer_requirement(requirement):
    requirement_text = requirement.lower().strip()
    return {
        "monthly_sales": any(
            keyword in requirement_text
            for keyword in (
                "monthly sales",
                "sales by month",
                "month wise sales"
            )
        ),
        "top_10_customers": bool(
            re.search(r"\btop(?:\s+\d+)?\s+customers?\b", requirement_text)
        ),
        "profit_margin": any(
            keyword in requirement_text
            for keyword in ("profit margin", "profit percentage", "margin")
        ),
        "missing_values": any(
            keyword in requirement_text
            for keyword in (
                "missing values",
                "missing data",
                "clean missing"
            )
        )
    }


def suggest_column(columns, candidates):
    normalized_columns = [
        (str(column).casefold(), column)
        for column in columns
    ]

    for candidate in candidates:
        normalized_candidate = candidate.casefold()
        for normalized_column, column in normalized_columns:
            if (
                normalized_candidate == normalized_column
                or normalized_candidate in normalized_column
            ):
                return column

    return None


def analyze_requirements(df, requirement):

    # 1. Validate input
    if not isinstance(requirement, str) or not requirement.strip():
        raise ValueError("Customer requirement cannot be empty.")

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    if df.empty:
        raise ValueError("Dataset is empty.")

    requirement_text = requirement.lower().strip()
    keyword_text = re.sub(r"\b(top)\s+\d+\b", r"\1", requirement_text)

    detected_tasks = []
    missing_columns = []

    # 2. Detect customer requirements
    for requirement_id, rule in REQUIREMENT_RULES.items():

        matched_keyword = any(
            keyword in keyword_text
            for keyword in rule["keywords"]
        )

        if not matched_keyword:
            continue

        task = {
            "requirement_id": requirement_id,
            "description": rule["description"],
            "required_columns": rule["required_columns"],
            "missing_columns": [],
            "status": "ready"
        }

        # 3. Extract Top N
        if requirement_id in ["top_customers", "top_products"]:
            task["top_n"] = extract_top_n(requirement_text)

        # 4. Check required columns
        missing = [
            column
            for column in rule["required_columns"]
            if column not in df.columns
        ]

        task["missing_columns"] = missing

        if missing:
            task["status"] = "needs_attention"
            missing_columns.extend(missing)

        detected_tasks.append(task)

    # 5. Unsupported requirement
    if not detected_tasks:
        raise ValueError(
            "Requirement not recognized. "
            "Please provide a supported business analysis requirement."
        )

    # 6. Remove duplicate missing columns
    missing_columns = list(dict.fromkeys(missing_columns))

    # 7. Generate report
    total_tasks = len(detected_tasks)

    ready_tasks = sum(
        1 for task in detected_tasks
        if task["status"] == "ready"
    )

    overall_status = (
        "ready"
        if ready_tasks == total_tasks
        else "needs_attention"
    )

    return {
        "total_tasks": total_tasks,
        "ready_tasks": ready_tasks,
        "overall_status": overall_status,
        "detected_tasks": detected_tasks,
        "missing_columns": missing_columns
    }
