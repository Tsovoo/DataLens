
import pandas as pd

from datalens.processor import (
    clean_dataset,
    fill_missing_values,
    get_data_overview,
    get_missing_values,
    remove_duplicates,
)


def test_get_data_overview():
    df = pd.DataFrame({
        "Name": ["Alice", "Bob"],
        "Age": [20, 25],
    })

    result = get_data_overview(df)

    assert result["rows"] == 2
    assert result["columns"] == 2
    assert result["missing_values"] == 0


def test_remove_duplicates():
    df = pd.DataFrame({
        "Name": ["Alice", "Alice", "Bob"],
    })

    result = remove_duplicates(df)

    assert len(result) == 2


def test_get_missing_values():
    df = pd.DataFrame({
        "Age": [20, None, 30],
    })

    result = get_missing_values(df)

    assert result.loc["Age", "Missing Values"] == 1


def test_fill_missing_values():
    df = pd.DataFrame({
        "Age": [20, None, 30],
        "Name": ["Alice", None, "Bob"],
    })

    result = fill_missing_values(df)

    assert result.isnull().sum().sum() == 0
    assert result.loc[1, "Name"] == "Unknown"


def test_clean_dataset():
    df = pd.DataFrame({
        "Age": [20, 20, None],
    })

    result = clean_dataset(df)

    assert len(result) == 2
    assert result.isnull().sum().sum() == 0
