"""Feature engineering utilities."""

import pandas as pd


def create_basic_features(df: pd.DataFrame) -> pd.DataFrame:
    """Create basic features from raw data.

    Args:
        df: Input DataFrame.

    Returns:
        DataFrame with engineered features.
    """
    df_features = df.copy()
    # Add feature engineering logic here
    return df_features


def handle_missing_values(df: pd.DataFrame, method: str = "mean") -> pd.DataFrame:
    """Handle missing values in DataFrame.

    Args:
        df: Input DataFrame.
        method: Imputation method ('mean', 'median', 'drop').

    Returns:
        DataFrame with missing values handled.

    Raises:
        ValueError: If method is not supported.
    """
    if method == "drop":
        return df.dropna()
    elif method == "mean":
        return df.fillna(df.mean(numeric_only=True))
    elif method == "median":
        return df.fillna(df.median(numeric_only=True))
    else:
        raise ValueError(f"Unsupported method: {method}")


def normalize_features(df: pd.DataFrame, columns: list[str] | None = None) -> pd.DataFrame:
    """Normalize numerical features to [0, 1] range.

    Args:
        df: Input DataFrame.
        columns: List of columns to normalize. If None, normalizes all numeric columns.

    Returns:
        DataFrame with normalized features.
    """
    df_normalized = df.copy()

    if columns is None:
        columns = df_normalized.select_dtypes(include=["number"]).columns.tolist()

    for col in columns:
        if col in df_normalized.columns:
            min_val = df_normalized[col].min()
            max_val = df_normalized[col].max()
            df_normalized[col] = (df_normalized[col] - min_val) / (max_val - min_val)

    return df_normalized
