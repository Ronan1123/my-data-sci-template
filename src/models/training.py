"""Model training utilities."""

from typing import Any, Optional

import numpy as np
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split


def split_data(
    X: np.ndarray,
    y: np.ndarray,
    test_size: float = 0.2,
    random_state: int = 42,
    **kwargs: Any,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Split data into train and test sets.

    Args:
        X: Feature matrix.
        y: Target vector.
        test_size: Proportion of data for testing.
        random_state: Random seed for reproducibility.
        **kwargs: Additional arguments for train_test_split.

    Returns:
        Tuple of (X_train, X_test, y_train, y_test).
    """
    return train_test_split(
        X, y, test_size=test_size, random_state=random_state, **kwargs
    )


def evaluate_classification(
    y_true: np.ndarray, y_pred: np.ndarray, labels: Optional[list[str]] = None
) -> dict[str, Any]:
    """Evaluate classification model performance.

    Args:
        y_true: True labels.
        y_pred: Predicted labels.
        labels: Optional list of label names.

    Returns:
        Dictionary with evaluation metrics.
    """
    return {
        "accuracy": accuracy_score(y_true, y_pred),
        "confusion_matrix": confusion_matrix(y_true, y_pred),
        "classification_report": classification_report(
            y_true, y_pred, target_names=labels, output_dict=True
        ),
    }


def cross_validate(
    model: Any,
    X: np.ndarray,
    y: np.ndarray,
    cv: int = 5,
) -> dict[str, Any]:
    """Perform k-fold cross validation.

    Args:
        model: Sklearn-compatible model.
        X: Feature matrix.
        y: Target vector.
        cv: Number of folds.

    Returns:
        Dictionary with cross-validation results.
    """
    from sklearn.model_selection import cross_validate

    scores = cross_validate(model, X, y, cv=cv)

    return {
        "mean_train_score": scores["train_score"].mean(),
        "std_train_score": scores["train_score"].std(),
        "mean_test_score": scores["test_score"].mean(),
        "std_test_score": scores["test_score"].std(),
    }
