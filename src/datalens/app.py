
import pandas as pd
import streamlit as st

from datalens.processor import (
    clean_dataset,
    get_data_overview,
    get_missing_values,
)
from datalens.visualizer import (
    create_bar_chart,
    create_histogram,
    create_scatter_plot,
)

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="DataLens",
    page_icon="📊",
    layout="wide",
)

# ==========================================
# HEADER
# ==========================================

st.title("📊 DataLens")
st.subheader("数据清洗与可视化分析平台")

st.markdown(
    """
    **DataLens** is an open-source data analysis tool.

    Upload your CSV or Excel dataset to explore,
    analyze, clean and visualize your data.
    """
)

st.divider()


# ==========================================
# FILE UPLOAD
# ==========================================

uploaded_file = st.file_uploader(
    "📁 Upload your dataset",
    type=["csv", "xlsx"],
)

if uploaded_file is None:

    st.info("Please upload a CSV or Excel file to get started.")

    st.markdown(
        """
        ### Main Features

        - 📂 CSV and Excel file support
        - 🔍 Dataset overview
        - 🧹 Missing value detection
        - 🔄 Duplicate removal
        - 📊 Interactive data visualization
        - 📥 Download cleaned datasets
        """
    )

else:

    try:

        # ==========================================
        # LOAD DATA
        # ==========================================

        if uploaded_file.name.lower().endswith(".csv"):

            df = pd.read_csv(uploaded_file)

        else:

            df = pd.read_excel(uploaded_file)

        if df.empty:
            st.warning("The uploaded dataset is empty.")
            st.stop()

        st.success("Dataset uploaded successfully!")

        # ==========================================
        # DATA PREVIEW
        # ==========================================

        st.header("1. Data Preview")

        st.write(f"File name: {uploaded_file.name}")

        st.dataframe(
            df.head(100),
            use_container_width=True,
        )

        # ==========================================
        # DATA OVERVIEW
        # ==========================================

        st.header("2. Dataset Overview")

        overview = get_data_overview(df)

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Rows", overview["rows"])

        col2.metric("Total Columns", overview["columns"])

        col3.metric(
            "Missing Values",
            overview["missing_values"],
        )

        col4.metric(
            "Duplicate Rows",
            overview["duplicate_rows"],
        )

        # ==========================================
        # MISSING VALUES
        # ==========================================

        st.header("3. Missing Values Analysis")

        missing = get_missing_values(df)

        if missing.empty:

            st.success("No missing values found!")

        else:

            st.dataframe(
                missing,
                use_container_width=True,
            )

        # ==========================================
        # DATA VISUALIZATION
        # ==========================================

        st.header("4. Data Visualization")

        numeric_columns = df.select_dtypes(
            include="number"
        ).columns.tolist()

        categorical_columns = df.select_dtypes(
            exclude="number"
        ).columns.tolist()

        chart_type = st.selectbox(
            "Select chart type",
            [
                "Histogram",
                "Bar Chart",
                "Scatter Plot",
            ],
        )

        if chart_type == "Histogram":

            if numeric_columns:

                column = st.selectbox(
                    "Select numeric column",
                    numeric_columns,
                    key="histogram_column",
                )

                fig = create_histogram(df, column)

                st.plotly_chart(
                    fig,
                    use_container_width=True,
                )

            else:

                st.warning("No numeric columns available.")

        elif chart_type == "Bar Chart":

            if categorical_columns:

                column = st.selectbox(
                    "Select categorical column",
                    categorical_columns,
                    key="bar_column",
                )

                fig = create_bar_chart(df, column)

                st.plotly_chart(
                    fig,
                    use_container_width=True,
                )

            else:

                st.warning("No categorical columns available.")

        elif chart_type == "Scatter Plot":

            if len(numeric_columns) >= 2:

                col1, col2 = st.columns(2)

                with col1:

                    x_column = st.selectbox(
                        "X-axis",
                        numeric_columns,
                        key="scatter_x",
                    )

                with col2:

                    y_column = st.selectbox(
                        "Y-axis",
                        numeric_columns,
                        index=1,
                        key="scatter_y",
                    )

                fig = create_scatter_plot(
                    df,
                    x_column,
                    y_column,
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True,
                )

            else:

                st.warning(
                    "At least two numeric columns are required."
                )

        # ==========================================
        # DATA CLEANING
        # ==========================================

        st.header("5. Data Cleaning")

        st.write(
            "Select the operations you want to apply "
            "to your dataset."
        )

        remove_dup = st.checkbox(
            "Remove duplicate rows",
            value=True,
        )

        fill_missing = st.checkbox(
            "Fill missing values",
            value=True,
        )

        if st.button(
            "🧹 Clean Dataset",
            type="primary",
        ):

            cleaned_df = clean_dataset(
                df,
                remove_duplicate_rows=remove_dup,
                fill_missing=fill_missing,
            )

            st.session_state["cleaned_df"] = cleaned_df

            st.success("Data cleaning completed!")

        # ==========================================
        # CLEANED DATASET
        # ==========================================

        if "cleaned_df" in st.session_state:

            cleaned_df = st.session_state["cleaned_df"]

            st.header("6. Cleaned Dataset")

            st.dataframe(
                cleaned_df.head(100),
                use_container_width=True,
            )

            st.write(
                f"Rows before cleaning: {len(df)}"
            )

            st.write(
                f"Rows after cleaning: {len(cleaned_df)}"
            )

            st.write(
                f"Remaining missing values: "
                f"{int(cleaned_df.isnull().sum().sum())}"
            )

            # ==========================================
            # DOWNLOAD
            # ==========================================

            csv_data = cleaned_df.to_csv(
                index=False
            ).encode("utf-8-sig")

            st.download_button(
                label="📥 Download Cleaned CSV",
                data=csv_data,
                file_name="cleaned_data.csv",
                mime="text/csv",
            )

    except Exception as error: # noqa: BLE001

        st.error(
            f"Unable to process the uploaded file: {error}"
        )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "DataLens | Open-source Data Cleaning "
    "and Visualization Platform"
)
