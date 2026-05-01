"""Tests for feature engineering utilities."""

import numpy as np
import pandas as pd
import pytest

from src.features.engineering import handle_missing_values, normalize_features


@pytest.fixture
def sample_dataframe_with_nan():
    """Create a sample DataFrame with missing values."""
    return pd.DataFrame({
        "a": [1.0, 2.0, np.nan, 4.0],
        "b": [5.0, np.nan, np.nan, 8.0],
        "c": [9.0, 10.0, 11.0, 12.0],
    })


@pytest.fixture
def sample_dataframe_numeric():
    """Create a sample DataFrame with numeric data."""
    return pd.DataFrame({
        "a": [1.0, 2.0, 3.0, 4.0],
        "b": [10.0, 20.0, 30.0, 40.0],
        "c": [100.0, 200.0, 300.0, 400.0],
    })


def test_handle_missing_values_drop(sample_dataframe_with_nan):
    """Test dropping missing values."""
    result = handle_missing_values(sample_dataframe_with_nan, method="drop")

    assert result.isna().sum().sum() == 0
    assert len(result) == 1  # Only first row has no NaN


def test_handle_missing_values_mean(sample_dataframe_with_nan):
    """Test filling missing values with mean."""
    result = handle_missing_values(sample_dataframe_with_nan, method="mean")

    assert result.isna().sum().sum() == 0
    assert len(result) == len(sample_dataframe_with_nan)


def test_handle_missing_values_median(sample_dataframe_with_nan):
    """Test filling missing values with median."""
    result = handle_missing_values(sample_dataframe_with_nan, method="median")

    assert result.isna().sum().sum() == 0
    assert len(result) == len(sample_dataframe_with_nan)


def test_handle_missing_values_invalid_method(sample_dataframe_with_nan):
    """Test that invalid method raises error."""
    with pytest.raises(ValueError):
        handle_missing_values(sample_dataframe_with_nan, method="invalid")


def test_normalize_features_all_columns(sample_dataframe_numeric):
    """Test normalizing all numeric columns."""
    result = normalize_features(sample_dataframe_numeric)

    for col in result.columns:
        assert result[col].min() >= 0
        assert result[col].max() <= 1


def test_normalize_features_specific_columns(sample_dataframe_numeric):
    """Test normalizing specific columns."""
    result = normalize_features(sample_dataframe_numeric, columns=["a"])

    assert result["a"].min() >= 0
    assert result["a"].max() <= 1
    # Column 'b' should be unchanged
    assert result["b"].min() > 1


def test_normalize_features_nonexistent_column(sample_dataframe_numeric):
    """Test normalizing nonexistent column is skipped."""
    result = normalize_features(sample_dataframe_numeric, columns=["nonexistent"])

    # DataFrame should remain unchanged
    pd.testing.assert_frame_equal(result, sample_dataframe_numeric)
