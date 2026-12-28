
import pandas as pd
import plotly.express as px


def create_histogram(df: pd.DataFrame, column: str):
    """Create a histogram for a numeric column."""
    return px.histogram(
        df,
        x=column,
        title=f"Distribution of {column}",
        template="plotly_white",
    )


def create_bar_chart(df: pd.DataFrame, column: str):
    """Create a bar chart for a categorical column."""
    counts = df[column].value_counts().reset_index()
    counts.columns = [column, "Count"]

    return px.bar(
        counts,
        x=column,
        y="Count",
        title=f"Distribution of {column}",
        template="plotly_white",
    )


def create_scatter_plot(
    df: pd.DataFrame,
    x_column: str,
    y_column: str,
):
    """Create a scatter plot for two numeric columns."""
    return px.scatter(
        df,
        x=x_column,
        y=y_column,
        title=f"{x_column} vs {y_column}",
        template="plotly_white",
    )
