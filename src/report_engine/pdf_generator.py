
import io
import pandas as pd
import streamlit as st

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)


def generate_business_report(
    analysis_result,
    requirement_result=None,
    dataset=None
):
    """Generate a professional business analysis PDF."""

    if not isinstance(analysis_result, dict):
        raise ValueError("Invalid analysis result.")

    buffer = io.BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=35,
        leftMargin=35,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    story = []

    # Title
    story.append(
        Paragraph(
            "UDAY AI - BUSINESS ANALYSIS REPORT",
            styles["Title"]
        )
    )

    story.append(Spacer(1, 20))

    story.append(
        Paragraph(
            "Automated Business Intelligence Report",
            styles["Heading2"]
        )
    )

    story.append(Spacer(1, 15))

    # KPI Section
    kpis = analysis_result.get("kpis", {})

    story.append(
        Paragraph("Business Performance KPIs", styles["Heading2"])
    )

    if isinstance(kpis, dict):

        table_data = [["Metric", "Value"]]

        for key, value in kpis.items():

            table_data.append([
                str(key).replace("_", " ").title(),
                str(value)
            ])

        table = Table(
            table_data,
            colWidths=[250, 200]
        )

        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.navy),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("PADDING", (0, 0), (-1, -1), 8),
        ]))

        story.append(table)

    story.append(Spacer(1, 20))

    # Customer Analysis
    customers = analysis_result.get(
        "customer_analysis", {}
    )

    story.append(
        Paragraph("Top Customer Analysis", styles["Heading2"])
    )

    if isinstance(customers, dict):
        customers = customers.get("top_customers")

    if isinstance(customers, pd.DataFrame) and not customers.empty:

        customer_data = [
            [str(col) for col in customers.columns]
        ]

        for _, row in customers.head(10).iterrows():
            customer_data.append([
                str(value) for value in row.tolist()
            ])

        customer_table = Table(
            customer_data,
            repeatRows=1
        )

        customer_table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("FONTSIZE", (0, 0), (-1, -1), 8),
            ("PADDING", (0, 0), (-1, -1), 5),
        ]))

        story.append(customer_table)

    else:
        story.append(
            Paragraph(
                "Customer analysis is not available.",
                styles["BodyText"]
            )
        )

    story.append(Spacer(1, 20))

    # Monthly Trends
    trends = analysis_result.get("trend_analysis", {})

    if isinstance(trends, dict):
        trends = trends.get("monthly_trends")

    story.append(
        Paragraph("Monthly Business Trends", styles["Heading2"])
    )

    if isinstance(trends, pd.DataFrame) and not trends.empty:

        trend_data = [
            [str(col) for col in trends.columns]
        ]

        for _, row in trends.head(20).iterrows():
            trend_data.append([
                str(value) for value in row.tolist()
            ])

        trend_table = Table(
            trend_data,
            repeatRows=1
        )

        trend_table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.navy),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("FONTSIZE", (0, 0), (-1, -1), 8),
        ]))

        story.append(trend_table)

    else:
        story.append(
            Paragraph(
                "Monthly trends are not available.",
                styles["BodyText"]
            )
        )

    story.append(Spacer(1, 20))

    # Business Insights
    insights = analysis_result.get(
        "business_insights", []
    )

    story.append(
        Paragraph("Business Insights", styles["Heading2"])
    )

    if isinstance(insights, (list, tuple)):

        for insight in insights:
            story.append(
                Paragraph(
                    f"- {str(insight)}",
                    styles["BodyText"]
                )
            )

    elif isinstance(insights, str):
        story.append(
            Paragraph(insights, styles["BodyText"])
        )

    story.append(Spacer(1, 20))

    # Dataset Information
    if isinstance(dataset, pd.DataFrame):

        story.append(
            Paragraph("Dataset Information", styles["Heading2"])
        )

        story.append(
            Paragraph(
                f"Total Rows: {len(dataset)}",
                styles["BodyText"]
            )
        )

        story.append(
            Paragraph(
                f"Total Columns: {len(dataset.columns)}",
                styles["BodyText"]
            )
        )

    # Build PDF
    doc.build(story)

    buffer.seek(0)

    return buffer.getvalue()


def render_pdf_download(
    analysis_result,
    requirement_result=None,
    dataset=None
):

    try:

        pdf_bytes = generate_business_report(
            analysis_result,
            requirement_result,
            dataset
        )

        st.download_button(
            label="Download Business Analysis Report (PDF)",
            data=pdf_bytes,
            file_name="UDAY_AI_Business_Report.pdf",
            mime="application/pdf"
        )

    except Exception as e:

        st.error(f"PDF Generation Error: {e}")
