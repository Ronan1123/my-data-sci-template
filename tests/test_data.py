"""Tests for data loading utilities."""

import tempfile
from pathlib import Path

import pandas as pd
import pytest

from src.data.loaders import load_csv, load_parquet, save_csv, save_parquet


@pytest.fixture
def sample_dataframe():
    """Create a sample DataFrame for testing."""
    return pd.DataFrame({
        "id": [1, 2, 3],
        "name": ["Alice", "Bob", "Charlie"],
        "value": [10.5, 20.3, 15.8],
    })


@pytest.fixture
def temp_data_dir():
    """Create a temporary directory for test data."""
    with tempfile.TemporaryDirectory() as tmpdir:
        yield tmpdir


def test_save_and_load_csv(sample_dataframe, temp_data_dir):
    """Test saving and loading CSV files."""
    filepath = Path(temp_data_dir) / "test.csv"

    save_csv(sample_dataframe, str(filepath))
    loaded_df = load_csv(str(filepath))

    assert loaded_df.shape == sample_dataframe.shape
    assert list(loaded_df.columns) == list(sample_dataframe.columns)


def test_save_and_load_parquet(sample_dataframe, temp_data_dir):
    """Test saving and loading Parquet files."""
    filepath = Path(temp_data_dir) / "test.parquet"

    save_parquet(sample_dataframe, str(filepath))
    loaded_df = load_parquet(str(filepath))

    assert loaded_df.shape == sample_dataframe.shape
    assert list(loaded_df.columns) == list(sample_dataframe.columns)


def test_load_nonexistent_file():
    """Test loading from a nonexistent file raises error."""
    with pytest.raises(FileNotFoundError):
        load_csv("nonexistent.csv")


def test_save_creates_directories(sample_dataframe, temp_data_dir):
    """Test that save creates parent directories if needed."""
    filepath = Path(temp_data_dir) / "subdir" / "test.csv"

    save_csv(sample_dataframe, str(filepath))

    assert filepath.exists()
    assert filepath.parent.exists()
