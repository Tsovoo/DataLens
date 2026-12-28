
import pandas as pd


def get_data_overview(df: pd.DataFrame) -> dict:
    """Return basic information about a dataset."""
    return {
        "rows": len(df),
        "columns": len(df.columns),
        "missing_values": int(df.isnull().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum()),
        "memory_usage": int(df.memory_usage(deep=True).sum()),
    }


def get_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """Return missing value counts and percentages."""
    missing = df.isnull().sum()
    result = pd.DataFrame({
        "Missing Values": missing,
        "Percentage (%)": (missing / len(df) * 100).round(2)
        if len(df) > 0 else 0,
    })
    return result[result["Missing Values"] > 0]


def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    """Remove duplicate rows."""
    return df.drop_duplicates().reset_index(drop=True)


def fill_missing_values(
    df: pd.DataFrame,
    method: str = "auto"
) -> pd.DataFrame:
    """Fill missing values in numeric and text columns."""
    result = df.copy()

    for column in result.columns:
        if result[column].isnull().sum() == 0:
            continue

        if pd.api.types.is_numeric_dtype(result[column]):
            if method == "mean":
                value = result[column].mean()
            elif method == "median":
                value = result[column].median()
            else:
                value = result[column].median()

            result[column] = result[column].fillna(value)

        else:
            if method == "drop":
                continue
            result[column] = result[column].fillna("Unknown")

    if method == "drop":
        result = result.dropna()

    return result.reset_index(drop=True)


def clean_dataset(
    df: pd.DataFrame,
    remove_duplicate_rows: bool = True,
    fill_missing: bool = True,
) -> pd.DataFrame:
    """Clean a dataset using selected operations."""
    result = df.copy()

    if remove_duplicate_rows:
        result = remove_duplicates(result)

    if fill_missing:
        result = fill_missing_values(result)

    return result
