"""Tests for model training utilities."""

import numpy as np
import pytest
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier

from src.models.training import (
    cross_validate,
    evaluate_classification,
    split_data,
)


@pytest.fixture
def iris_data():
    """Load iris dataset for testing."""
    iris = load_iris()
    return iris.data, iris.target, iris.target_names


def test_split_data_shapes(iris_data):
    """Test that data is split correctly."""
    X, y, _ = iris_data
    X_train, X_test, y_train, y_test = split_data(X, y, test_size=0.2)

    assert X_train.shape[0] + X_test.shape[0] == X.shape[0]
    assert y_train.shape[0] + y_test.shape[0] == y.shape[0]
    assert X_train.shape[1] == X.shape[1]
    assert X_test.shape[1] == X.shape[1]


def test_split_data_test_size(iris_data):
    """Test that test_size parameter is respected."""
    X, y, _ = iris_data
    test_size = 0.3
    X_train, X_test, y_train, y_test = split_data(X, y, test_size=test_size)

    actual_test_ratio = X_test.shape[0] / X.shape[0]
    # Allow 5% tolerance for randomness
    assert abs(actual_test_ratio - test_size) < 0.05


def test_evaluate_classification(iris_data):
    """Test classification evaluation."""
    X, y, labels = iris_data

    # Train a simple classifier
    model = RandomForestClassifier(random_state=42)
    model.fit(X, y)
    y_pred = model.predict(X)

    # Evaluate
    results = evaluate_classification(y, y_pred, labels=labels)

    assert "accuracy" in results
    assert "confusion_matrix" in results
    assert "classification_report" in results

    # Check accuracy is in valid range
    assert 0 <= results["accuracy"] <= 1

    # Check confusion matrix shape
    assert results["confusion_matrix"].shape == (len(labels), len(labels))


def test_evaluate_classification_perfect_prediction():
    """Test evaluation with perfect predictions."""
    y_true = np.array([0, 1, 2, 0, 1, 2])
    y_pred = np.array([0, 1, 2, 0, 1, 2])

    results = evaluate_classification(y_true, y_pred)

    assert results["accuracy"] == 1.0


def test_cross_validate(iris_data):
    """Test cross validation."""
    X, y, _ = iris_data

    model = RandomForestClassifier(random_state=42)
    results = cross_validate(model, X, y, cv=5)

    assert "mean_train_score" in results
    assert "std_train_score" in results
    assert "mean_test_score" in results
    assert "std_test_score" in results

    # Check scores are in valid range
    assert 0 <= results["mean_train_score"] <= 1
    assert 0 <= results["mean_test_score"] <= 1
