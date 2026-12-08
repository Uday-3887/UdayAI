
import streamlit as st
import pandas as pd
import plotly.express as px


# =====================================================
# UDAY AI - DYNAMIC VISUALIZATION DASHBOARD ENGINE
# =====================================================

def is_empty(value):
    """Safely check whether an object is empty or missing."""

    if value is None:
        return True

    if isinstance(value, pd.DataFrame):
        return value.empty

    if isinstance(value, pd.Series):
        return value.empty

    if isinstance(value, (dict, list, tuple, set, str)):
        return len(value) == 0

    return False


# =====================================================
# KPI CARDS
# =====================================================

def render_kpi_cards(kpis):

    st.subheader("Business Performance KPIs")

    if not isinstance(kpis, dict) or is_empty(kpis):
        st.info("Business KPIs are not available.")
        return

    metrics = [
        ("Total Sales", "total_sales", "₹{:,.2f}"),
        ("Total Profit", "total_profit", "₹{:,.2f}"),
        ("Average Sales", "average_sales", "₹{:,.2f}"),
        ("Profit Margin", "profit_margin", "{:.2f}%"),
        ("Total Customers", "total_customers", "{:,}"),
        ("Transactions", "total_transactions", "{:,}")
    ]

    available = [
        item for item in metrics
        if kpis.get(item[1]) is not None
    ]

    for start in range(0, len(available), 3):

        columns = st.columns(3)

        for col, item in zip(
            columns,
            available[start:start + 3]
        ):

            label, key, format_string = item
            value = kpis[key]

            try:
                if key in (
                    "total_customers",
                    "total_transactions"
                ):
                    display_value = format_string.format(
                        int(value)
                    )
                else:
                    display_value = format_string.format(
                        float(value)
                    )

                col.metric(label, display_value)

            except (ValueError, TypeError):
                col.metric(label, "N/A")


# =====================================================
# MONTHLY SALES AND PROFIT CHARTS
# =====================================================

def render_monthly_charts(trends):

    if not isinstance(trends, pd.DataFrame):
        st.info("Monthly trend data is not available.")
        return

    if trends.empty:
        st.info("Monthly trend data is empty.")
        return

    if "Month" not in trends.columns:
        st.warning("Month column is missing.")
        return

    st.subheader("Monthly Business Trends")

    if "Sales" in trends.columns:

        fig_sales = px.bar(
            trends,
            x="Month",
            y="Sales",
            title="Monthly Sales Analysis",
            text_auto=".2s"
        )

        st.plotly_chart(
            fig_sales,
            use_container_width=True
        )

    if "Profit" in trends.columns:

        fig_profit = px.line(
            trends,
            x="Month",
            y="Profit",
            markers=True,
            title="Monthly Profit Trend"
        )

        st.plotly_chart(
            fig_profit,
            use_container_width=True
        )

    if not {"Sales", "Profit"}.intersection(
        trends.columns
    ):
        st.info("Sales and Profit columns are unavailable.")


# =====================================================
# TOP CUSTOMER ANALYSIS
# =====================================================

def render_customer_chart(
    customer_analysis,
    customer_column="Customer ID"
):

    if isinstance(customer_analysis, pd.DataFrame):

        customers = customer_analysis

    elif isinstance(customer_analysis, dict):

        customers = customer_analysis.get(
            "top_customers"
        )

    else:
        st.info("Customer analysis is not available.")
        return

    if not isinstance(customers, pd.DataFrame):
        st.info("Customer data is not available.")
        return

    if customers.empty:
        st.info("No customer data available.")
        return

    if customer_column not in customers.columns:
        st.warning(
            f"Customer column '{customer_column}' not found."
        )
        return

    if "Sales" not in customers.columns:
        st.warning("Sales column not found.")
        return

    st.subheader("Top 10 Customers by Sales")

    fig = px.bar(
        customers.head(10),
        x=customer_column,
        y="Sales",
        color="Sales",
        text_auto=".2s",
        title="Top Customers Revenue Analysis"
    )

    fig.update_layout(
        xaxis_title="Customer",
        yaxis_title="Total Sales"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# =====================================================
# PROFIT MARGIN VISUALIZATION
# =====================================================

def render_profit_margin_chart(trends):

    if not isinstance(trends, pd.DataFrame):
        return

    if trends.empty:
        return

    if "Profit Margin (%)" not in trends.columns:
        st.info("Profit Margin data is not available.")
        return

    if "Month" not in trends.columns:
        st.warning("Month column is missing.")
        return

    st.subheader("Profit Margin Analysis")

    fig = px.line(
        trends,
        x="Month",
        y="Profit Margin (%)",
        markers=True,
        title="Monthly Profit Margin Trend"
    )

    fig.update_layout(
        yaxis_title="Profit Margin (%)",
        xaxis_title="Month"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# =====================================================
# BUSINESS INSIGHTS
# =====================================================

def render_business_insights(insights):

    st.subheader("AI Generated Business Insights")

    if is_empty(insights):
        st.info("No business insights available.")
        return

    if isinstance(insights, pd.DataFrame):

        for _, row in insights.iterrows():
            st.success(f"💡 {row.to_dict()}")

    elif isinstance(insights, (list, tuple)):

        for insight in insights:
            st.success(f"💡 {insight}")

    elif isinstance(insights, str):

        st.success(f"💡 {insights}")

    else:
        st.info("Unsupported business insights format.")


# =====================================================
# REQUIREMENT-BASED CHART SELECTION
# =====================================================

def get_requirement_ids(requirement_result):

    if not isinstance(requirement_result, dict):
        return set()

    result = requirement_result.get(
        "requirement_result",
        requirement_result
    )

    if not isinstance(result, dict):
        return set()

    tasks = result.get("detected_tasks", [])

    if not isinstance(tasks, (list, tuple)):
        return set()

    return {
        task.get("requirement_id")
        for task in tasks
        if isinstance(task, dict)
        and task.get("status") == "ready"
        and task.get("requirement_id")
    }


def should_render(requirement_ids, aliases):

    # No explicit requirements: show all charts.
    if not requirement_ids:
        return True

    return bool(
        requirement_ids.intersection(aliases)
    )


# =====================================================
# MAIN DASHBOARD CONTROLLER
# =====================================================

def render_business_dashboard(
    analysis_result,
    requirement_result=None,
    customer_column="Customer ID"
):

    # Validate analysis result
    if not isinstance(analysis_result, dict):
        st.error(
            "Invalid analysis result. Expected a dictionary."
        )
        return

    if analysis_result.get("status") != "completed":
        st.warning(
            "Business analysis is not completed."
        )
        return

    # Extract analysis sections
    kpis = analysis_result.get("kpis", {})

    customers = analysis_result.get(
        "customer_analysis",
        {}
    )

    trends = analysis_result.get(
        "trend_analysis",
        {}
    )

    insights = analysis_result.get(
        "business_insights",
        []
    )

    # Support both dictionary and direct DataFrame trends
    if isinstance(trends, pd.DataFrame):
        monthly_trends = trends

    elif isinstance(trends, dict):
        monthly_trends = trends.get("monthly_trends")

    else:
        monthly_trends = None

    # Extract requirement IDs
    requirement_ids = get_requirement_ids(
        requirement_result
    )

    # Dashboard heading
    st.title(
        "UDAY AI - Business Intelligence Dashboard"
    )

    st.caption(
        "Automated Business Analysis and Visualization"
    )

    # 1. KPI CARDS
    render_kpi_cards(kpis)

    st.divider()

    # 2. MONTHLY SALES AND PROFIT
    if should_render(
        requirement_ids,
        {
            "monthly_sales",
            "sales_trend",
            "monthly_trends"
        }
    ):

        render_monthly_charts(
            monthly_trends
        )

    # 3. CUSTOMER ANALYSIS
    if should_render(
        requirement_ids,
        {
            "top_customers",
            "customer_analysis"
        }
    ):

        render_customer_chart(
            customers,
            customer_column=customer_column
        )

    # 4. PROFIT MARGIN
    if should_render(
        requirement_ids,
        {
            "profit_margin",
            "profitability_analysis"
        }
    ):

        render_profit_margin_chart(
            monthly_trends
        )

    st.divider()

    # 5. BUSINESS INSIGHTS
    render_business_insights(
        insights
    )

    st.success(
        "UDAY AI Dashboard Generated Successfully!"
    )

