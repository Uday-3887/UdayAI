
import plotly.express as px
import pandas as pd


def create_bar_chart(df, x_column, y_column):

    chart = px.bar(
        df,
        x=x_column,
        y=y_column,
        title=f"{y_column} by {x_column}",
        template="plotly_dark",
        color=x_column
    )

    return chart


def create_pie_chart(df, column):

    counts = df[column].value_counts().head(10)

    chart = px.pie(
        names=counts.index,
        values=counts.values,
        title=f"{column} Distribution",
        template="plotly_dark",
        hole=0.4
    )

    return chart


def create_line_chart(df, x_column, y_column):

    chart = px.line(
        df,
        x=x_column,
        y=y_column,
        title=f"{y_column} Trend",
        template="plotly_dark",
        markers=True
    )

    return chart


def create_histogram(df, column):

    chart = px.histogram(
        df,
        x=column,
        title=f"{column} Distribution",
        template="plotly_dark"
    )

    return chart


def create_scatter_chart(df, x_column, y_column):

    chart = px.scatter(
        df,
        x=x_column,
        y=y_column,
        title=f"{x_column} vs {y_column}",
        template="plotly_dark"
    )

    return chart
