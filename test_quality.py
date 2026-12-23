import pandas as pd
from azure_data_toolkit.quality import validate_dataframe


def test_valid_dataframe_passes():
    df = pd.DataFrame({"id": [1, 2], "name": ["A", "B"]})
    report = validate_dataframe(
        df,
        required_columns=["id", "name"],
        non_null_columns=["id"],
        unique_key=["id"],
    )
    assert report.passed
    assert report.errors == ()


def test_null_and_duplicate_keys_are_reported():
    df = pd.DataFrame({"id": [1, 1, None], "name": ["A", "B", "C"]})
    report = validate_dataframe(df, non_null_columns=["id"], unique_key=["id"])
    assert not report.passed
    assert any("null" in error for error in report.errors)
    assert any("duplicate" in error for error in report.errors)


def test_missing_required_column_is_reported():
    df = pd.DataFrame({"id": [1]})
    report = validate_dataframe(df, required_columns=["id", "name"])
    assert not report.passed
    assert "name" in report.errors[0]
