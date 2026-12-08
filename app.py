
import io
import os
import hashlib
import traceback
import importlib

import pandas as pd
import streamlit as st
import plotly.express as px

# =========================================================
# UDAY AI - INTELLIGENT DATA ANALYST AGENT
# =========================================================

st.set_page_config(
    page_title="UDAY AI | Data Analyst Agent",
    page_icon="📊",
    layout="wide"
)

from src.ui.theme import apply_theme, render_brand

apply_theme()


# =========================================================
# JARVIS INTERFACE THEME - UI ONLY
# =========================================================

# =========================================================
# UDAY AI - PREMIUM ENTERPRISE JARVIS UI
# UI ONLY - NO BACKEND CHANGES
# =========================================================

st.markdown("""
<style>

/* GLOBAL */
:root {
    --bg: #07101c;
    --panel: #0d1b2a;
    --panel2: #102439;
    --cyan: #00d9ff;
    --blue: #168bff;
    --text: #eaf6ff;
    --muted: #8da9bd;
}

.stApp {
    background:
        radial-gradient(ellipse at 80% 0%, rgba(0,217,255,.09), transparent 35%),
        linear-gradient(135deg,#050b13,#091727 55%,#07111e);
    color: var(--text);
}

[data-testid="stHeader"] {
    background: rgba(5,12,22,.88);
}

.block-container {
    max-width: 1550px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}

h1,h2,h3 {
    color: #effaff !important;
    font-weight: 700 !important;
    letter-spacing: .3px;
}

p, label {
    color: #c4d8e8;
}

/* SIDEBAR */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#071321,#0a1d30);
    border-right: 1px solid rgba(0,217,255,.22);
}

section[data-testid="stSidebar"] > div {
    padding-top: 1.5rem;
}

section[data-testid="stSidebar"] [role="radiogroup"] {
    gap: 8px;
}

section[data-testid="stSidebar"] [role="radiogroup"] label {
    background: rgba(16,37,57,.75);
    border: 1px solid rgba(0,217,255,.12);
    border-radius: 11px;
    padding: 11px 13px;
    transition: .2s ease;
}

section[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background: rgba(0,217,255,.10);
    border-color: var(--cyan);
}

section[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
    background: linear-gradient(100deg,rgba(0,160,220,.25),rgba(0,217,255,.08));
    border: 1px solid var(--cyan);
    box-shadow: 0 0 15px rgba(0,217,255,.12);
}

/* HEADER */
.jarvis-header {
    position: relative;
    overflow: hidden;
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 27px 30px;
    margin-bottom: 22px;
    border: 1px solid rgba(0,217,255,.30);
    border-radius: 18px;
    background: linear-gradient(110deg,#0b2034,#102f48,#0a1b2d);
    box-shadow: 0 10px 35px rgba(0,0,0,.25);
}

.jarvis-header:after {
    content: "";
    position: absolute;
    width: 230px;
    height: 230px;
    right: 10%;
    top: -170px;
    border: 1px solid rgba(0,217,255,.35);
    border-radius: 50%;
    box-shadow: 0 0 0 20px rgba(0,217,255,.035),
                0 0 0 45px rgba(0,217,255,.025);
}

.jarvis-brand {
    font-size: 34px;
    font-weight: 850;
    letter-spacing: 4px;
    color: #fff;
    text-shadow: 0 0 20px rgba(0,217,255,.4);
}

.jarvis-subtitle {
    font-size: 11px;
    letter-spacing: 2.5px;
    color: #8cbdd5;
    margin-top: 7px;
    text-transform: uppercase;
}

.jarvis-status {
    font-size: 11px;
    letter-spacing: 1.4px;
    padding: 10px 16px;
    border-radius: 30px;
    color: #6fffe1;
    background: rgba(0,255,190,.07);
    border: 1px solid rgba(0,255,190,.35);
}

/* KPI CARDS */
[data-testid="stMetric"] {
    background: linear-gradient(145deg,#112a40,#0b1c2d);
    border: 1px solid rgba(0,217,255,.20);
    border-radius: 15px;
    padding: 19px;
    box-shadow: 0 7px 22px rgba(0,0,0,.20);
    transition: .2s ease;
}

[data-testid="stMetric"]:hover {
    border-color: rgba(0,217,255,.65);
    transform: translateY(-2px);
}

[data-testid="stMetricLabel"] {
    color: #91b5cb !important;
}

[data-testid="stMetricValue"] {
    color: #f0fcff !important;
    font-weight: 750;
}

/* BUTTONS */
.stButton > button,
.stDownloadButton > button {
    background: linear-gradient(100deg,#08628c,#087eaa) !important;
    color: white !important;
    border: 1px solid rgba(0,217,255,.55) !important;
    border-radius: 10px !important;
    font-weight: 650 !important;
    min-height: 42px;
    transition: .2s ease;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    border-color: #9af5ff !important;
    box-shadow: 0 0 18px rgba(0,217,255,.25);
    transform: translateY(-2px);
}

/* INPUTS */
.stTextInput input,
.stTextArea textarea,
.stNumberInput input {
    background: #0b2032 !important;
    color: white !important;
    border: 1px solid rgba(0,217,255,.25) !important;
    border-radius: 10px !important;
}

[data-baseweb="select"] > div {
    background: #0b2032 !important;
    border-color: rgba(0,217,255,.25) !important;
    color: white !important;
}

[data-testid="stFileUploader"] section {
    background: rgba(12,35,54,.7);
    border: 1px dashed rgba(0,217,255,.45);
    border-radius: 13px;
}

/* DATA TABLE */
[data-testid="stDataFrame"],
[data-testid="stTable"] {
    border: 1px solid rgba(0,217,255,.18);
    border-radius: 12px;
    overflow: hidden;
}

/* EXPANDERS */
[data-testid="stExpander"] {
    background: rgba(12,31,49,.7);
    border: 1px solid rgba(0,217,255,.17);
    border-radius: 12px;
}

/* CHART CONTAINERS */
[data-testid="stPlotlyChart"] {
    background: rgba(12,30,47,.55);
    border: 1px solid rgba(0,217,255,.13);
    border-radius: 14px;
    padding: 8px;
}

/* DIVIDERS */
hr {
    border-color: rgba(0,217,255,.18) !important;
}

/* FOOTER */
.jarvis-footer {
    text-align: center;
    color: #7293a9;
    font-size: 10px;
    letter-spacing: 2.5px;
    padding: 25px 0 5px;
}

@media(max-width:700px) {
    .jarvis-header {
        flex-direction: column;
        align-items: flex-start;
        gap: 15px;
        padding: 20px;
    }
    .jarvis-brand {
        font-size: 27px;
    }
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# HEADER
# =========================================================


# =========================================================
# PREMIUM JARVIS HEADER
# =========================================================

st.markdown("""
<div class="jarvis-header">
    <div>
        <div class="jarvis-brand">◈ UDAY AI</div>
        <div class="jarvis-subtitle">
            Intelligent Data Analyst · Enterprise AI Platform
        </div>
    </div>
    <div class="jarvis-status">
        ● SYSTEM ONLINE &nbsp; | &nbsp; CORE ACTIVE
    </div>
</div>
""", unsafe_allow_html=True)

st.caption(
    "DATA INTELLIGENCE  /  AUTOMATION  /  BUSINESS ANALYTICS  /  AI INSIGHTS"
)


# =========================================================
# SESSION STATE
# =========================================================

DEFAULT_STATE = {
    "uploaded_df": None,
    "cleaned_df": None,
    "analysis_df": None,
    "requirement_analysis_df": None,
    "file_name": None,
    "file_signature": None,
    "cleaning_log": [],
    "requirement": "",
    "requirement_result": None,
    "business_result": None,
    "business_mapping": {},
    "formula_log": [],
    "formula_result": None,
    "pdf_bytes": None
}

for key, value in DEFAULT_STATE.items():
    if key not in st.session_state:
        st.session_state[key] = value

# =========================================================
# SAFE MODULE IMPORT
# =========================================================

IMPORT_ERRORS = []


def load_function(module_name, function_name):
    try:
        module = importlib.import_module(module_name)
        return getattr(module, function_name)

    except Exception as error:
        IMPORT_ERRORS.append(
            f"{module_name}.{function_name}: {error}"
        )
        return None


clean_dataset = load_function(
    "src.data_cleaner.cleaner",
    "clean_dataset"
)

run_formula_engine = load_function(
    "src.formula_engine.formula_engine",
    "run_formula_engine"
)

analyze_requirements = load_function(
    "src.requirement_engine.requirement_analyzer",
    "analyze_requirements"
)

map_dataset_columns = load_function(
    "src.requirement_engine.column_mapper",
    "map_dataset_columns"
)

execute_requirement_formulas = load_function(
    "src.requirement_engine.requirement_formula_engine",
    "execute_requirement_formulas"
)

run_business_analysis = load_function(
    "src.business_analysis.business_analyzer",
    "run_business_analysis"
)

render_business_dashboard = load_function(
    "src.visualization.dashboard_engine",
    "render_business_dashboard"
)

generate_pdf_report = load_function(
    "src.report_engine.pdf_generator",
    "generate_business_report"
)

generate_data_summary = load_function(
    "src.analysis.analyzer",
    "generate_data_summary"
)

# =========================================================
# HELPER FUNCTIONS
# =========================================================

def get_dataframe(value):

    if isinstance(value, pd.DataFrame):
        return value

    if isinstance(value, dict):
        for key in (
            "cleaned_df",
            "analysis_df",
            "processed_df",
            "data",
            "df",
            "result"
        ):
            candidate = value.get(key)

            if isinstance(candidate, pd.DataFrame):
                return candidate

    if isinstance(value, (tuple, list)):
        for item in value:
            if isinstance(item, pd.DataFrame):
                return item

    return None


def get_active_df():

    keys = (
        "requirement_analysis_df",
        "analysis_df",
        "cleaned_df",
        "uploaded_df"
    )

    for key in keys:
        value = st.session_state.get(key)

        if isinstance(value, pd.DataFrame):
            return value

    return None


def normalize_column_name(name):

    return (
        str(name)
        .lower()
        .strip()
        .replace("_", " ")
        .replace("-", " ")
    )


def detect_column(df, keywords):

    if not isinstance(df, pd.DataFrame):
        return None

    for keyword in keywords:
        normalized_keyword = normalize_column_name(keyword)

        for column in df.columns:
            normalized_column = normalize_column_name(column)

            if normalized_column == normalized_keyword:
                return column

    for keyword in keywords:
        normalized_keyword = normalize_column_name(keyword)

        for column in df.columns:
            normalized_column = normalize_column_name(column)

            if normalized_keyword in normalized_column:
                return column

    return None


def number_format(value):

    try:
        if value is None or pd.isna(value):
            return "0.00"

        return f"{float(value):,.2f}"

    except (ValueError, TypeError):
        return "0.00"


def show_error(error):

    st.error(str(error))

    with st.expander("Technical Error Details"):
        st.code(traceback.format_exc())


def safe_numeric(series):

    return pd.to_numeric(
        series.astype(str).str.replace(",", "", regex=False),
        errors="coerce"
    )


def select_column(label, df, default=None, key=None):

    columns = list(df.columns)
    options = ["None"] + columns

    index = 0

    if default in columns:
        index = columns.index(default) + 1

    selected = st.selectbox(
        label,
        options,
        index=index,
        key=key
    )

    return None if selected == "None" else selected


def clear_analysis_results():

    st.session_state.analysis_df = None
    st.session_state.requirement_analysis_df = None
    st.session_state.requirement_result = None
    st.session_state.business_result = None
    st.session_state.business_mapping = {}
    st.session_state.formula_result = None
    st.session_state.formula_log = []
    st.session_state.pdf_bytes = None


# =========================================================
# FORMULA ENGINE - FALLBACK
# =========================================================

def fallback_formula_engine(
    df,
    sales_col=None,
    profit_col=None,
    quantity_col=None,
    price_col=None,
    cost_col=None
):

    result = df.copy()
    logs = []

    if (
        quantity_col
        and price_col
        and quantity_col in result.columns
        and price_col in result.columns
    ):

        quantity = safe_numeric(result[quantity_col])
        price = safe_numeric(result[price_col])

        result["Calculated Sales"] = quantity * price

        logs.append(
            "Calculated Sales = Quantity × Unit Price"
        )

    if sales_col and sales_col in result.columns:

        result["Total Sales"] = safe_numeric(
            result[sales_col]
        )

        logs.append("Created Total Sales")

    elif "Calculated Sales" in result.columns:

        result["Total Sales"] = result["Calculated Sales"]

    if profit_col and profit_col in result.columns:

        result["Total Profit"] = safe_numeric(
            result[profit_col]
        )

        logs.append("Created Total Profit")

    elif cost_col and "Total Sales" in result.columns:

        cost = safe_numeric(result[cost_col])

        result["Total Profit"] = (
            result["Total Sales"] - cost
        )

        logs.append(
            "Total Profit = Total Sales - Cost"
        )

    if (
        "Total Profit" in result.columns
        and "Total Sales" in result.columns
    ):

        result["Profit Margin (%)"] = (
            result["Total Profit"]
            .div(
                result["Total Sales"].where(
                    result["Total Sales"] != 0
                )
            ) * 100
        ).fillna(0)

        logs.append(
            "Profit Margin = Profit / Sales × 100"
        )

    if "Total Sales" in result.columns:

        order_col = detect_column(
            result,
            ["Order ID", "Order Number", "Transaction ID"]
        )

        orders = (
            result[order_col].nunique()
            if order_col
            else len(result)
        )

        if orders:
            result["Average Order Value"] = (
                result["Total Sales"].sum() / orders
            )

            logs.append("Calculated Average Order Value")

    return result, logs


# =========================================================
# MANUAL FORMULA ENGINE EXECUTION
# =========================================================

def execute_formula_engine(
    df,
    sales_col=None,
    profit_col=None,
    quantity_col=None,
    price_col=None,
    cost_col=None
):

    working_df = df.copy()

    if run_formula_engine is not None:
        try:
            custom_result = run_formula_engine(
                working_df.copy()
            )

            returned_df = get_dataframe(custom_result)

            if returned_df is not None:
                return returned_df.copy(), [
                    "Project Formula Engine executed successfully."
                ]

        except Exception as error:
            IMPORT_ERRORS.append(
                f"Project Formula Engine fallback: {error}"
            )

    return fallback_formula_engine(
        working_df,
        sales_col,
        profit_col,
        quantity_col,
        price_col,
        cost_col
    )


# =========================================================
# BUSINESS ANALYSIS ENGINE
# =========================================================

def business_analysis(
    df,
    sales_col=None,
    profit_col=None,
    customer_col=None,
    date_col=None,
    top_n=10
):

    result = {}

    if not isinstance(df, pd.DataFrame) or df.empty:
        return result

    if sales_col and sales_col in df.columns:

        sales = safe_numeric(df[sales_col])

        result["total_sales"] = float(sales.sum())

        result["average_sales"] = (
            float(sales.mean())
            if sales.notna().any()
            else 0
        )

    if profit_col and profit_col in df.columns:

        profit = safe_numeric(df[profit_col])

        result["total_profit"] = float(profit.sum())

    if sales_col and profit_col:

        total_sales = result.get("total_sales", 0)
        total_profit = result.get("total_profit", 0)

        result["profit_margin"] = (
            total_profit / total_sales * 100
            if total_sales != 0
            else 0
        )

    if (
        customer_col
        and sales_col
        and customer_col in df.columns
        and sales_col in df.columns
    ):

        customer_data = df[
            [customer_col, sales_col]
        ].copy()

        customer_data[sales_col] = safe_numeric(
            customer_data[sales_col]
        )

        customer_data = customer_data.dropna(
            subset=[customer_col, sales_col]
        )

        result["top_customers"] = (
            customer_data.groupby(
                customer_col,
                as_index=False
            )[sales_col]
            .sum()
            .sort_values(
                sales_col,
                ascending=False
            )
            .head(int(top_n))
            .rename(
                columns={
                    customer_col: "Customer ID",
                    sales_col: "Sales"
                }
            )
        )

        result["total_customers"] = int(
            customer_data[customer_col].nunique()
        )

    if (
        date_col
        and sales_col
        and date_col in df.columns
        and sales_col in df.columns
    ):

        monthly = df.copy()

        monthly[date_col] = pd.to_datetime(
            monthly[date_col],
            format="mixed",
            errors="coerce"
        )

        monthly[sales_col] = safe_numeric(
            monthly[sales_col]
        )

        if profit_col and profit_col in monthly.columns:
            monthly[profit_col] = safe_numeric(
                monthly[profit_col]
            )

        monthly = monthly.dropna(
            subset=[date_col, sales_col]
        )

        if not monthly.empty:

            monthly["Month"] = (
                monthly[date_col]
                .dt.to_period("M")
                .astype(str)
            )

            aggregation = {
                "Sales": (sales_col, "sum")
            }

            if profit_col and profit_col in monthly.columns:
                aggregation["Profit"] = (
                    profit_col,
                    "sum"
                )

            monthly_result = (
                monthly.groupby("Month")
                .agg(**aggregation)
                .reset_index()
                .sort_values("Month")
            )

            if "Profit" in monthly_result.columns:
                monthly_result["Profit Margin (%)"] = (
                    monthly_result["Profit"]
                    .div(
                        monthly_result["Sales"].where(
                            monthly_result["Sales"] != 0
                        )
                    ) * 100
                ).fillna(0)

            result["monthly_sales"] = monthly_result

    result["total_transactions"] = len(df)

    return result


# =========================================================
# REQUIREMENT RESULT -> BUSINESS RESULT
# =========================================================

def build_requirement_business_result(
    formula_result,
    source_df
):

    mapping = formula_result.get("mapping", {})

    sales_col = mapping.get("sales")
    profit_col = mapping.get("profit")
    customer_col = mapping.get("customer")
    date_col = mapping.get("date")

    result_df = formula_result.get("dataframe")

    if not isinstance(result_df, pd.DataFrame):
        return {}

    business_result = business_analysis(
        result_df,
        sales_col=sales_col,
        profit_col=profit_col,
        customer_col=customer_col,
        date_col=date_col,
        top_n=10
    )

    metrics = formula_result.get("metrics", {})

    for key in (
        "total_sales",
        "total_profit",
        "profit_margin",
        "average_sales"
    ):

        if key in metrics:
            business_result[key] = metrics[key]

    monthly = formula_result.get("monthly_sales")

    if isinstance(monthly, pd.DataFrame) and not monthly.empty:

        monthly = monthly.copy()

        if "Monthly Sales" in monthly.columns:
            monthly = monthly.rename(
                columns={"Monthly Sales": "Sales"}
            )

        business_result["monthly_sales"] = monthly

    customers = formula_result.get("top_customers")

    if isinstance(customers, pd.DataFrame) and not customers.empty:

        customers = customers.copy()

        if "Total Sales" in customers.columns:
            customers = customers.rename(
                columns={"Total Sales": "Sales"}
            )

        if customer_col and customer_col in customers.columns:
            customers = customers.rename(
                columns={customer_col: "Customer ID"}
            )

        business_result["top_customers"] = customers

    return business_result


# =========================================================
# SIDEBAR NAVIGATION
# =========================================================

st.sidebar.title("🚀 UDAY AI")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Data Cleaning",
        "Customer Requirement",
        "Formula Engine",
        "Business Analysis",
        "Data Analysis",
        "Visualization Dashboard",
        "PDF Report"
    ]
)

st.sidebar.divider()

uploaded_file = st.sidebar.file_uploader(
    "Upload CSV Dataset",
    type=["csv"]
)

# =========================================================
# CSV UPLOAD
# =========================================================

if uploaded_file is not None:

    try:
        file_bytes = uploaded_file.getvalue()

        signature = hashlib.md5(
            file_bytes
        ).hexdigest()

        if signature != st.session_state.file_signature:

            uploaded_df = pd.read_csv(
                io.BytesIO(file_bytes)
            )

            st.session_state.uploaded_df = uploaded_df
            st.session_state.cleaned_df = None
            st.session_state.analysis_df = None
            st.session_state.requirement_analysis_df = None

            st.session_state.file_name = uploaded_file.name
            st.session_state.file_signature = signature

            st.session_state.cleaning_log = []
            st.session_state.requirement = ""
            st.session_state.requirement_result = None
            st.session_state.business_result = None
            st.session_state.business_mapping = {}
            st.session_state.formula_log = []
            st.session_state.formula_result = None
            st.session_state.pdf_bytes = None

            st.sidebar.success("Dataset uploaded successfully!")

    except Exception as error:
        st.sidebar.error(f"Upload Error: {error}")


# =========================================================
# HOME PAGE
# =========================================================

if page == "Home":

    st.header("🏠 Dataset Overview")

    uploaded_df = st.session_state.uploaded_df

    if not isinstance(uploaded_df, pd.DataFrame):

        st.info("Upload your CSV dataset to get started.")

    else:

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("Rows", len(uploaded_df))
        c2.metric("Columns", len(uploaded_df.columns))
        c3.metric(
            "Missing Values",
            int(uploaded_df.isna().sum().sum())
        )
        c4.metric(
            "Duplicate Rows",
            int(uploaded_df.duplicated().sum())
        )

        st.subheader("Dataset Preview")

        st.dataframe(
            uploaded_df.head(20),
            width="stretch"
        )

        info_df = pd.DataFrame({
            "Column": uploaded_df.columns,
            "Data Type": uploaded_df.dtypes.astype(str).values,
            "Missing Values": uploaded_df.isna().sum().values,
            "Unique Values": uploaded_df.nunique().values
        })

        st.subheader("Dataset Information")

        st.dataframe(
            info_df,
            width="stretch"
        )

        

# =========================================================
# DATA CLEANING
# =========================================================

elif page == "Data Cleaning":

    st.header("🧹 Intelligent Data Cleaning")

    original_df = st.session_state.uploaded_df

    if not isinstance(original_df, pd.DataFrame):

        st.warning("Upload a dataset first.")

    else:

        strategy = st.selectbox(
            "Missing Value Strategy",
            [
                "Mean",
                "Median",
                "Mode",
                "Drop Rows",
                "Fill with 0"
            ]
        )

        remove_duplicates = st.checkbox(
            "Remove Duplicate Rows",
            value=True
        )

        remove_empty_columns = st.checkbox(
            "Remove Empty Columns",
            value=True
        )

        if st.button(
            "🚀 Start Cleaning",
            type="primary"
        ):

            try:

                cleaned = original_df.copy()
                logs = []

                if remove_empty_columns:

                    before = len(cleaned.columns)

                    cleaned = cleaned.dropna(
                        axis=1,
                        how="all"
                    )

                    logs.append(
                        f"Removed {before - len(cleaned.columns)} empty columns"
                    )

                if remove_duplicates:

                    before = len(cleaned)

                    cleaned = cleaned.drop_duplicates()

                    logs.append(
                        f"Removed {before - len(cleaned)} duplicate rows"
                    )

                numeric_cols = cleaned.select_dtypes(
                    include="number"
                ).columns

                categorical_cols = cleaned.select_dtypes(
                    exclude="number"
                ).columns

                if strategy == "Drop Rows":

                    before = len(cleaned)

                    cleaned = cleaned.dropna()

                    logs.append(
                        f"Removed {before - len(cleaned)} incomplete rows"
                    )

                elif strategy == "Fill with 0":

                    cleaned[numeric_cols] = cleaned[
                        numeric_cols
                    ].fillna(0)

                    cleaned[categorical_cols] = cleaned[
                        categorical_cols
                    ].fillna("Unknown")

                    logs.append(
                        "Filled missing values with 0 / Unknown"
                    )

                elif strategy in ("Mean", "Median"):

                    for column in numeric_cols:

                        fill_value = (
                            cleaned[column].mean()
                            if strategy == "Mean"
                            else cleaned[column].median()
                        )

                        cleaned[column] = cleaned[column].fillna(
                            fill_value
                        )

                    for column in categorical_cols:

                        mode = cleaned[column].mode(dropna=True)

                        fill_value = (
                            mode.iloc[0]
                            if not mode.empty
                            else "Unknown"
                        )

                        cleaned[column] = cleaned[column].fillna(
                            fill_value
                        )

                    logs.append(
                        f"Filled missing values using {strategy}"
                    )

                elif strategy == "Mode":

                    for column in cleaned.columns:

                        mode = cleaned[column].mode(dropna=True)

                        if not mode.empty:
                            cleaned[column] = cleaned[column].fillna(
                                mode.iloc[0]
                            )

                    logs.append(
                        "Filled missing values using Mode"
                    )

                st.session_state.cleaned_df = cleaned.copy()
                st.session_state.analysis_df = cleaned.copy()

                st.session_state.requirement_analysis_df = None
                st.session_state.requirement_result = None
                st.session_state.business_result = None
                st.session_state.formula_result = None
                st.session_state.formula_log = []
                st.session_state.pdf_bytes = None

                st.session_state.cleaning_log = logs

                st.success(
                    "Data Cleaning completed successfully!"
                )

            except Exception as error:
                show_error(error)

        cleaned_df = st.session_state.cleaned_df

        if isinstance(cleaned_df, pd.DataFrame):

            st.subheader("Cleaned Dataset")

            c1, c2, c3 = st.columns(3)

            c1.metric("Rows", len(cleaned_df))
            c2.metric("Columns", len(cleaned_df.columns))
            c3.metric(
                "Missing Values",
                int(cleaned_df.isna().sum().sum())
            )

            st.dataframe(
                cleaned_df.head(50),
                width="stretch"
            )

            st.subheader("Cleaning Log")

            for log in st.session_state.cleaning_log:
                st.write("✅", log)

            st.download_button(
                "⬇️ Download Cleaned CSV",
                data=cleaned_df.to_csv(index=False).encode("utf-8"),
                file_name="uday_ai_cleaned_data.csv",
                mime="text/csv"
            )


# =========================================================
# CUSTOMER REQUIREMENT
# =========================================================

elif page == "Customer Requirement":

    st.header("📝 Customer Requirement Analysis")

    source_df = st.session_state.cleaned_df

    if not isinstance(source_df, pd.DataFrame):
        source_df = st.session_state.uploaded_df

    if not isinstance(source_df, pd.DataFrame):

        st.warning("Upload a dataset first.")

    else:

        st.info(
            "Enter the customer's business requirement. "
            "UDAY AI will map columns and execute supported formulas."
        )

        requirement = st.text_area(
            "Enter Customer Business Requirement",
            value=st.session_state.requirement,
            height=150,
            placeholder=(
                "Analyze monthly sales, identify top 10 customers, "
                "calculate profit margin and generate business insights."
            )
        )

        if st.button(
            "🔍 Analyze Customer Requirement",
            type="primary"
        ):

            if not requirement.strip():

                st.warning("Please enter a customer requirement.")

            elif execute_requirement_formulas is None:

                st.error(
                    "Requirement Formula Engine could not be imported. "
                    "Check src/requirement_engine/requirement_formula_engine.py"
                )

            else:

                try:

                    with st.spinner(
                        "UDAY AI is mapping columns and executing formulas..."
                    ):

                        st.session_state.requirement = requirement

                        formula_result = execute_requirement_formulas(
                            source_df.copy(),
                            requirement
                        )

                        if not isinstance(formula_result, dict):
                            raise TypeError(
                                "Requirement Formula Engine must return a dictionary."
                            )

                        result_df = formula_result.get("dataframe")

                        if not isinstance(result_df, pd.DataFrame):
                            raise ValueError(
                                "Formula Engine did not return a valid DataFrame."
                            )

                        st.session_state.requirement_result = formula_result

                        st.session_state.requirement_analysis_df = (
                            result_df.copy()
                        )

                        st.session_state.analysis_df = result_df.copy()

                        business_result = build_requirement_business_result(
                            formula_result,
                            source_df
                        )

                        st.session_state.business_result = business_result

                        mapping = formula_result.get("mapping", {})

                        st.session_state.business_mapping = {
                            "sales": mapping.get("sales"),
                            "profit": mapping.get("profit"),
                            "customer": mapping.get("customer"),
                            "date": mapping.get("date")
                        }

                        if analyze_requirements is not None:

                            try:

                                custom_result = analyze_requirements(
                                    requirement,
                                    source_df.copy()
                                )

                                st.session_state.requirement_result[
                                    "custom_engine_result"
                                ] = custom_result

                            except Exception as custom_error:

                                IMPORT_ERRORS.append(
                                    f"Optional Requirement Analyzer: {custom_error}"
                                )

                        st.session_state.pdf_bytes = None

                    st.success(
                        "Customer Requirement Analysis completed successfully!"
                    )

                except Exception as error:
                    show_error(error)

        result = st.session_state.requirement_result

        if isinstance(result, dict):

            st.divider()

            st.subheader("1. Automatic Column Mapping")

            mapping = result.get("mapping", {})

            mapping_df = pd.DataFrame(
                [
                    {
                        "Business Field": field.title(),
                        "Detected Column": column if column else "Not Found"
                    }
                    for field, column in mapping.items()
                ]
            )

            st.dataframe(
                mapping_df,
                width="stretch"
            )

            st.subheader("2. Business KPI Results")

            metrics = result.get("metrics", {})

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Total Sales",
                number_format(metrics.get("total_sales", 0))
            )

            col2.metric(
                "Total Profit",
                number_format(metrics.get("total_profit", 0))
            )

            col3.metric(
                "Profit Margin",
                f"{number_format(metrics.get('profit_margin', 0))}%"
            )

            col4, col5 = st.columns(2)

            col4.metric(
                "Average Sales",
                number_format(metrics.get("average_sales", 0))
            )

            result_df = result.get("dataframe")

            col5.metric(
                "Total Transactions",
                len(result_df) if isinstance(result_df, pd.DataFrame) else 0
            )

            st.subheader("3. Monthly Sales Analysis")

            monthly_sales = result.get("monthly_sales")

            if isinstance(monthly_sales, pd.DataFrame) and not monthly_sales.empty:

                st.dataframe(
                    monthly_sales,
                    width="stretch"
                )

                sales_metric = (
                    "Monthly Sales"
                    if "Monthly Sales" in monthly_sales.columns
                    else "Sales"
                )

                if sales_metric in monthly_sales.columns:

                    fig = px.line(
                        monthly_sales,
                        x="Month",
                        y=sales_metric,
                        markers=True,
                        title="Monthly Sales Trend"
                    )

                    st.plotly_chart(
                        fig,
                        width="stretch"
                    )

            else:
                st.info(
                    "Monthly Sales was not requested or required columns were unavailable."
                )

            st.subheader("4. Top 10 Customers")

            top_customers = result.get("top_customers")

            if isinstance(top_customers, pd.DataFrame) and not top_customers.empty:

                st.dataframe(
                    top_customers,
                    width="stretch"
                )

            else:
                st.info(
                    "Top Customers was not requested or required columns were unavailable."
                )

            st.subheader("5. Executed Formulas")

            executed = result.get("executed_formulas", [])

            if executed:
                for formula in executed:
                    st.write("✅", formula)
            else:
                st.info("No formulas were executed.")

            st.subheader("6. Requirement Validation")

            missing = result.get("missing_requirements", [])

            if missing:
                for item in missing:
                    st.warning(item)
            else:
                st.success(
                    "All detected requirements were processed successfully."
                )

            st.subheader("7. Final Processed Dataset")

            if isinstance(result_df, pd.DataFrame):

                st.dataframe(
                    result_df.head(100),
                    width="stretch"
                )

                st.download_button(
                    "⬇️ Download Requirement Analysis Dataset",
                    data=result_df.to_csv(index=False).encode("utf-8"),
                    file_name="uday_ai_requirement_analysis.csv",
                    mime="text/csv"
                )


# =========================================================
# FORMULA ENGINE PAGE
# =========================================================

elif page == "Formula Engine":

    st.header("⚙️ UDAY AI Formula Engine")

    formula_source = st.session_state.cleaned_df

    if not isinstance(formula_source, pd.DataFrame):
        formula_source = st.session_state.uploaded_df

    if not isinstance(formula_source, pd.DataFrame):

        st.warning("Upload a dataset first.")

    else:

        st.info(
            "Select columns to create calculated business fields."
        )

        sales_default = detect_column(
            formula_source,
            ["Sales", "Revenue", "Amount"]
        )

        profit_default = detect_column(
            formula_source,
            ["Profit"]
        )

        quantity_default = detect_column(
            formula_source,
            ["Quantity", "Qty"]
        )

        price_default = detect_column(
            formula_source,
            ["Unit Price", "Price"]
        )

        cost_default = detect_column(
            formula_source,
            ["Cost", "Expense"]
        )

        sales_col = select_column(
            "Sales Column",
            formula_source,
            sales_default,
            "formula_sales"
        )

        profit_col = select_column(
            "Profit Column",
            formula_source,
            profit_default,
            "formula_profit"
        )

        quantity_col = select_column(
            "Quantity Column",
            formula_source,
            quantity_default,
            "formula_quantity"
        )

        price_col = select_column(
            "Unit Price Column",
            formula_source,
            price_default,
            "formula_price"
        )

        cost_col = select_column(
            "Cost Column",
            formula_source,
            cost_default,
            "formula_cost"
        )

        if st.button(
            "⚡ Execute Formula Engine",
            type="primary"
        ):

            try:

                formula_df, logs = execute_formula_engine(
                    formula_source,
                    sales_col,
                    profit_col,
                    quantity_col,
                    price_col,
                    cost_col
                )

                st.session_state.formula_result = formula_df.copy()
                st.session_state.analysis_df = formula_df.copy()
                st.session_state.requirement_analysis_df = None
                st.session_state.formula_log = logs

                st.session_state.business_result = None
                st.session_state.pdf_bytes = None

                st.success(
                    "Formula Engine executed successfully!"
                )

            except Exception as error:
                show_error(error)

        formula_df = st.session_state.formula_result

        if isinstance(formula_df, pd.DataFrame):

            st.subheader("Calculated Dataset")

            st.dataframe(
                formula_df.head(100),
                width="stretch"
            )

            st.subheader("Formula Execution Log")

            for log in st.session_state.formula_log:
                st.write("✅", log)

            st.download_button(
                "⬇️ Download Calculated Dataset",
                data=formula_df.to_csv(index=False).encode("utf-8"),
                file_name="uday_ai_calculated_data.csv",
                mime="text/csv"
            )


# =========================================================
# BUSINESS ANALYSIS PAGE
# =========================================================

elif page == "Business Analysis":

    st.header("📈 Business Analysis Engine")

    analysis_source = get_active_df()

    if not isinstance(analysis_source, pd.DataFrame):

        st.warning("Upload a dataset first.")

    else:

        st.caption(
            "The Requirement Engine dataset is automatically selected "
            "when requirement analysis has been completed."
        )

        sales_default = detect_column(
            analysis_source,
            ["Sales", "Total Sales", "Calculated Sales", "Revenue", "Amount"]
        )

        profit_default = detect_column(
            analysis_source,
            ["Profit", "Total Profit", "Calculated Profit"]
        )

        customer_default = detect_column(
            analysis_source,
            ["Customer ID", "Customer Name", "Customer", "Client"]
        )

        date_default = detect_column(
            analysis_source,
            ["Order Date", "Transaction Date", "Date"]
        )

        sales_col = select_column(
            "Sales Column",
            analysis_source,
            sales_default,
            "business_sales"
        )

        profit_col = select_column(
            "Profit Column",
            analysis_source,
            profit_default,
            "business_profit"
        )

        customer_col = select_column(
            "Customer Column",
            analysis_source,
            customer_default,
            "business_customer"
        )

        date_col = select_column(
            "Date Column",
            analysis_source,
            date_default,
            "business_date"
        )

        top_n = st.number_input(
            "Top Customers",
            min_value=1,
            max_value=100,
            value=10
        )

        if st.button(
            "🚀 Run Business Analysis",
            type="primary"
        ):

            if not sales_col and not profit_col:

                st.error("Select a Sales or Profit column.")

            else:

                try:

                    result = business_analysis(
                        analysis_source,
                        sales_col,
                        profit_col,
                        customer_col,
                        date_col,
                        int(top_n)
                    )

                    if run_business_analysis is not None:

                        try:

                            custom_result = run_business_analysis(
                                analysis_source.copy(),
                                sales_column=sales_col,
                                profit_column=profit_col,
                                customer_column=customer_col,
                                date_column=date_col,
                                top_n=int(top_n)
                            )

                            if isinstance(custom_result, dict):
                                result["custom_analysis"] = custom_result

                        except Exception as custom_error:

                            IMPORT_ERRORS.append(
                                f"Optional Business Analyzer: {custom_error}"
                            )

                    st.session_state.business_result = result

                    st.session_state.business_mapping = {
                        "sales": sales_col,
                        "profit": profit_col,
                        "customer": customer_col,
                        "date": date_col,
                        "top_n": int(top_n)
                    }

                    st.session_state.analysis_df = analysis_source.copy()
                    st.session_state.pdf_bytes = None

                    st.success("Business Analysis completed!")

                except Exception as error:
                    show_error(error)

        result = st.session_state.business_result

        if isinstance(result, dict) and result:

            st.divider()

            st.subheader("📊 Business Performance KPIs")

            k1, k2, k3 = st.columns(3)

            k1.metric(
                "Total Sales",
                number_format(result.get("total_sales", 0))
            )

            k2.metric(
                "Total Profit",
                number_format(result.get("total_profit", 0))
            )

            k3.metric(
                "Profit Margin",
                f"{number_format(result.get('profit_margin', 0))}%"
            )

            k4, k5 = st.columns(2)

            k4.metric(
                "Average Sales",
                number_format(result.get("average_sales", 0))
            )

            k5.metric(
                "Transactions",
                result.get("total_transactions", 0)
            )

            customers = result.get("top_customers")

            if isinstance(customers, pd.DataFrame) and not customers.empty:

                st.subheader("🏆 Top Customers")

                st.dataframe(
                    customers,
                    width="stretch"
                )

            monthly = result.get("monthly_sales")

            if isinstance(monthly, pd.DataFrame) and not monthly.empty:

                st.subheader("📅 Monthly Business Trends")

                if "Sales" in monthly.columns:

                    fig = px.bar(
                        monthly,
                        x="Month",
                        y="Sales",
                        title="Monthly Sales Performance",
                        text_auto=".2s"
                    )

                    st.plotly_chart(
                        fig,
                        width="stretch"
                    )

                if "Profit" in monthly.columns:

                    fig = px.line(
                        monthly,
                        x="Month",
                        y="Profit",
                        markers=True,
                        title="Monthly Profit Trend"
                    )

                    st.plotly_chart(
                        fig,
                        width="stretch"
                    )

                if "Profit Margin (%)" in monthly.columns:

                    fig = px.line(
                        monthly,
                        x="Month",
                        y="Profit Margin (%)",
                        markers=True,
                        title="Monthly Profit Margin"
                    )

                    st.plotly_chart(
                        fig,
                        width="stretch"
                    )

            st.subheader("Processed Dataset")

            st.dataframe(
                analysis_source.head(50),
                width="stretch"
            )

            st.download_button(
                "⬇️ Download Business Analysis CSV",
                data=analysis_source.to_csv(index=False).encode("utf-8"),
                file_name="uday_ai_business_analysis.csv",
                mime="text/csv"
            )


# =========================================================
# GENERAL DATA ANALYSIS
# =========================================================

elif page == "Data Analysis":

    st.header("🔬 General Data Analysis")

    analysis_source = get_active_df()

    if not isinstance(analysis_source, pd.DataFrame):

        st.warning("Upload a dataset first.")

    else:

        st.subheader("Statistical Summary")

        try:

            if generate_data_summary is not None:

                summary = generate_data_summary(
                    analysis_source.copy()
                )

                st.write(summary)

            else:

                st.dataframe(
                    analysis_source.describe(
                        include="all"
                    ).T,
                    width="stretch"
                )

        except Exception:

            st.dataframe(
                analysis_source.describe(
                    include="all"
                ).T,
                width="stretch"
            )

        numeric_df = analysis_source.select_dtypes(
            include="number"
        )

        if not numeric_df.empty:

            st.subheader("Numerical Analysis")

            st.dataframe(
                numeric_df.describe().T,
                width="stretch"
            )

        categorical_cols = analysis_source.select_dtypes(
            exclude="number"
        ).columns

        st.subheader("Categorical Analysis")

        for column in categorical_cols:

            with st.expander(str(column)):

                st.dataframe(
                    analysis_source[column]
                    .value_counts()
                    .head(20),
                    width="stretch"
                )

        if len(numeric_df.columns) >= 2:

            st.subheader("Correlation Analysis")

            correlation = numeric_df.corr()

            fig = px.imshow(
                correlation,
                text_auto=".2f",
                aspect="auto",
                title="Correlation Heatmap",
                color_continuous_scale="RdBu_r"
            )

            st.plotly_chart(
                fig,
                width="stretch"
            )

        st.subheader("Outlier Detection")

        for column in numeric_df.columns:

            series = numeric_df[column].dropna()

            if series.empty:
                continue

            q1 = series.quantile(0.25)
            q3 = series.quantile(0.75)

            iqr = q3 - q1

            count = int(
                (
                    (series < q1 - 1.5 * iqr)
                    |
                    (series > q3 + 1.5 * iqr)
                ).sum()
            )

            st.write(
                f"**{column}:** {count} potential outliers"
            )


# =========================================================
# VISUALIZATION DASHBOARD
# =========================================================

elif page == "Visualization Dashboard":

    st.header("📊 Visualization Dashboard")

    dashboard_df = get_active_df()

    if not isinstance(dashboard_df, pd.DataFrame):

        st.warning("Upload a dataset first.")

    else:

        result = st.session_state.business_result

        if isinstance(result, dict) and result:

            st.subheader("Business KPIs")

            k1, k2, k3 = st.columns(3)

            k1.metric(
                "Total Sales",
                number_format(result.get("total_sales", 0))
            )

            k2.metric(
                "Total Profit",
                number_format(result.get("total_profit", 0))
            )

            k3.metric(
                "Profit Margin",
                f"{number_format(result.get('profit_margin', 0))}%"
            )

            monthly = result.get("monthly_sales")

            if isinstance(monthly, pd.DataFrame) and not monthly.empty:

                st.subheader("Monthly Business Trends")

                if "Sales" in monthly.columns:

                    st.plotly_chart(
                        px.bar(
                            monthly,
                            x="Month",
                            y="Sales",
                            title="Monthly Sales"
                        ),
                        width="stretch"
                    )

                if "Profit" in monthly.columns:

                    st.plotly_chart(
                        px.line(
                            monthly,
                            x="Month",
                            y="Profit",
                            markers=True,
                            title="Monthly Profit"
                        ),
                        width="stretch"
                    )

            customers = result.get("top_customers")

            if isinstance(customers, pd.DataFrame) and not customers.empty:

                st.subheader("Top Customers")

                if {"Customer ID", "Sales"}.issubset(customers.columns):

                    st.plotly_chart(
                        px.bar(
                            customers,
                            x="Customer ID",
                            y="Sales",
                            title="Top Customers by Sales"
                        ),
                        width="stretch"
                    )

        # OPTIONAL CUSTOM DASHBOARD ENGINE

        if (
            render_business_dashboard is not None
            and isinstance(result, dict)
            and result
        ):

            try:

                monthly = result.get("monthly_sales")
                customers = result.get("top_customers")

                dashboard_result = {
                    "status": "completed",
                    "kpis": {
                        "total_sales": result.get("total_sales"),
                        "total_profit": result.get("total_profit"),
                        "average_sales": result.get("average_sales"),
                        "profit_margin": result.get("profit_margin"),
                        "total_customers": result.get("total_customers"),
                        "total_transactions": result.get("total_transactions")
                    },
                    "customer_analysis": {
                        "top_customers": (
                            customers.copy()
                            if isinstance(customers, pd.DataFrame)
                            else pd.DataFrame()
                        )
                    },
                    "trend_analysis": {
                        "monthly_trends": (
                            monthly.copy()
                            if isinstance(monthly, pd.DataFrame)
                            else pd.DataFrame()
                        )
                    },
                    "business_insights": []
                }

                render_business_dashboard(
                    analysis_result=dashboard_result,
                    requirement_result={
                        "requirement_result": {
                            "detected_tasks": []
                        }
                    },
                    customer_column=(
                        st.session_state.business_mapping.get("customer")
                        or "Customer ID"
                    )
                )

            except Exception as error:

                st.warning(
                    f"Optional Dashboard Engine skipped: {error}"
                )

        st.divider()

        st.subheader("General Dataset Visualizations")

        numeric_cols = dashboard_df.select_dtypes(
            include="number"
        ).columns.tolist()

        categorical_cols = dashboard_df.select_dtypes(
            exclude="number"
        ).columns.tolist()

        if numeric_cols:

            selected = st.selectbox(
                "Select Numerical Column",
                numeric_cols,
                key="dashboard_numeric"
            )

            fig = px.histogram(
                dashboard_df,
                x=selected,
                nbins=30,
                title=f"{selected} Distribution"
            )

            st.plotly_chart(
                fig,
                width="stretch"
            )

        if categorical_cols:

            selected_category = st.selectbox(
                "Select Category Column",
                categorical_cols,
                key="dashboard_category"
            )

            category_counts = (
                dashboard_df[selected_category]
                .astype(str)
                .value_counts()
                .head(15)
                .reset_index()
            )

            category_counts.columns = [
                "Category",
                "Count"
            ]

            fig = px.bar(
                category_counts,
                x="Category",
                y="Count",
                title=f"{selected_category} Distribution"
            )

            st.plotly_chart(
                fig,
                width="stretch"
            )

        if len(numeric_cols) >= 2:

            st.subheader("Relationship Analysis")

            x_col = st.selectbox(
                "X Axis",
                numeric_cols,
                key="scatter_x"
            )

            y_col = st.selectbox(
                "Y Axis",
                numeric_cols,
                key="scatter_y"
            )

            fig = px.scatter(
                dashboard_df,
                x=x_col,
                y=y_col,
                title=f"{x_col} vs {y_col}"
            )

            st.plotly_chart(
                fig,
                width="stretch"
            )


# =========================================================
# PDF REPORT
# =========================================================

elif page == "PDF Report":

    st.header("📄 Business Analysis PDF Report")

    result = st.session_state.business_result

    if not isinstance(result, dict) or not result:

        st.info(
            "Run Customer Requirement Analysis or Business Analysis first."
        )

    else:

        st.subheader("Report Preview")

        st.write(
            "**Customer Requirement:**",
            st.session_state.requirement
            or "General Business Analysis"
        )

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Total Sales",
            number_format(result.get("total_sales", 0))
        )

        c2.metric(
            "Total Profit",
            number_format(result.get("total_profit", 0))
        )

        c3.metric(
            "Profit Margin",
            f"{number_format(result.get('profit_margin', 0))}%"
        )

        customers = result.get("top_customers")

        if isinstance(customers, pd.DataFrame) and not customers.empty:

            st.subheader("Top Customers Preview")

            st.dataframe(
                customers,
                width="stretch"
            )

        monthly = result.get("monthly_sales")

        if isinstance(monthly, pd.DataFrame) and not monthly.empty:

            st.subheader("Monthly Sales Preview")

            st.dataframe(
                monthly,
                width="stretch"
            )

        if generate_pdf_report is None:

            st.warning(
                "PDF Generator module is not available. "
                "Check src/report_engine/pdf_generator.py"
            )

        else:

            if st.button(
                "📄 Generate PDF Report",
                type="primary"
            ):

                try:

                    pdf_analysis = {
                        "status": "completed",
                        "kpis": {
                            "total_sales": result.get("total_sales", 0),
                            "total_profit": result.get("total_profit", 0),
                            "average_sales": result.get("average_sales", 0),
                            "profit_margin": result.get("profit_margin", 0),
                            "total_customers": result.get("total_customers", 0),
                            "total_transactions": result.get("total_transactions", 0)
                        },
                        "customer_analysis": {
                            "top_customers": (
                                customers.copy()
                                if isinstance(customers, pd.DataFrame)
                                else pd.DataFrame()
                            )
                        },
                        "trend_analysis": {
                            "monthly_trends": (
                                monthly.copy()
                                if isinstance(monthly, pd.DataFrame)
                                else pd.DataFrame()
                            )
                        },
                        "business_insights": [
                            f"Total Sales: {result.get('total_sales', 0):,.2f}",
                            f"Total Profit: {result.get('total_profit', 0):,.2f}",
                            f"Profit Margin: {result.get('profit_margin', 0):.2f}%"
                        ]
                    }

                    report_df = get_active_df()

                    pdf_bytes = generate_pdf_report(
                        analysis_result=pdf_analysis,
                        requirement_result=st.session_state.requirement_result,
                        dataset=report_df
                    )

                    if isinstance(pdf_bytes, bytearray):
                        pdf_bytes = bytes(pdf_bytes)

                    elif isinstance(pdf_bytes, str):

                        if os.path.exists(pdf_bytes):

                            with open(pdf_bytes, "rb") as file:
                                pdf_bytes = file.read()

                        else:

                            raise ValueError(
                                "PDF Generator returned an invalid file path."
                            )

                    if not isinstance(pdf_bytes, bytes):

                        raise TypeError(
                            "PDF Generator must return bytes or a valid file path."
                        )

                    st.session_state.pdf_bytes = pdf_bytes

                    st.success("PDF Generated Successfully!")

                except Exception as error:
                    show_error(error)

        if st.session_state.pdf_bytes:

            st.download_button(
                "⬇️ Download Business Report PDF",
                data=st.session_state.pdf_bytes,
                file_name="UDAY_AI_Business_Report.pdf",
                mime="application/pdf"
            )


# =========================================================
# SYSTEM MODULE STATUS
# =========================================================

with st.sidebar.expander("⚙️ System Module Status"):

    modules = {
        "Data Cleaner": clean_dataset,
        "Formula Engine": run_formula_engine,
        "Column Mapper": map_dataset_columns,
        "Requirement Formula Engine": execute_requirement_formulas,
        "Requirement Analyzer": analyze_requirements,
        "Business Analysis": run_business_analysis,
        "Dashboard Engine": render_business_dashboard,
        "PDF Generator": generate_pdf_report,
        "Data Summary": generate_data_summary
    }

    for name, function in modules.items():

        if function is not None:
            st.success(f"{name}: Loaded")

        else:
            st.warning(
                f"{name}: Built-in fallback / Unavailable"
            )

    if IMPORT_ERRORS:

        with st.expander("Import / Engine Errors"):

            for error in IMPORT_ERRORS:
                st.caption(error)


st.sidebar.divider()

st.sidebar.caption(
    "UDAY AI | Intelligent Data Analyst Agent"
)


st.markdown(
    '<div class="jarvis-footer">UDAY AI · JARVIS INTERFACE · INTELLIGENCE AT YOUR SERVICE</div>',
    unsafe_allow_html=True
)
