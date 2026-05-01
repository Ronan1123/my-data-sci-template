"""Data loading utilities."""

from pathlib import Path
from typing import Optional

import pandas as pd


def load_csv(filepath: str, **kwargs: dict) -> pd.DataFrame:
    """Load CSV file into a DataFrame.

    Args:
        filepath: Path to CSV file.
        **kwargs: Additional arguments passed to pd.read_csv.

    Returns:
        Loaded DataFrame.

    Raises:
        FileNotFoundError: If file doesn't exist.
    """
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {filepath}")

    return pd.read_csv(filepath, **kwargs)


def load_parquet(filepath: str, **kwargs: dict) -> pd.DataFrame:
    """Load Parquet file into a DataFrame.

    Args:
        filepath: Path to Parquet file.
        **kwargs: Additional arguments passed to pd.read_parquet.

    Returns:
        Loaded DataFrame.

    Raises:
        FileNotFoundError: If file doesn't exist.
    """
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {filepath}")

    return pd.read_parquet(filepath, **kwargs)


def save_csv(df: pd.DataFrame, filepath: str, **kwargs: dict) -> None:
    """Save DataFrame to CSV file.

    Args:
        df: DataFrame to save.
        filepath: Output file path.
        **kwargs: Additional arguments passed to df.to_csv.
    """
    Path(filepath).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(filepath, **kwargs)


def save_parquet(df: pd.DataFrame, filepath: str, **kwargs: dict) -> None:
    """Save DataFrame to Parquet file.

    Args:
        df: DataFrame to save.
        filepath: Output file path.
        **kwargs: Additional arguments passed to df.to_parquet.
    """
    Path(filepath).parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(filepath, **kwargs)
