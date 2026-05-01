"""Utility helper functions."""

import logging
from pathlib import Path
from typing import Any, Optional

import yaml


def setup_logging(
    log_file: Optional[str] = None,
    level: str = "INFO",
    format_str: Optional[str] = None,
) -> logging.Logger:
    """Set up logging configuration.

    Args:
        log_file: Optional log file path.
        level: Logging level (DEBUG, INFO, WARNING, ERROR).
        format_str: Optional custom format string.

    Returns:
        Configured logger instance.
    """
    log_format = (
        format_str
        or "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )

    logging.basicConfig(
        level=getattr(logging, level.upper()),
        format=log_format,
    )

    logger = logging.getLogger(__name__)

    if log_file:
        Path(log_file).parent.mkdir(parents=True, exist_ok=True)
        file_handler = logging.FileHandler(log_file)
        file_handler.setFormatter(logging.Formatter(log_format))
        logger.addHandler(file_handler)

    return logger


def load_yaml(filepath: str) -> dict[str, Any]:
    """Load YAML file.

    Args:
        filepath: Path to YAML file.

    Returns:
        Loaded YAML content as dictionary.

    Raises:
        FileNotFoundError: If file doesn't exist.
        yaml.YAMLError: If YAML is invalid.
    """
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {filepath}")

    with open(filepath) as f:
        return yaml.safe_load(f) or {}


def save_yaml(data: dict[str, Any], filepath: str) -> None:
    """Save data to YAML file.

    Args:
        data: Dictionary to save.
        filepath: Output file path.
    """
    Path(filepath).parent.mkdir(parents=True, exist_ok=True)
    with open(filepath, "w") as f:
        yaml.dump(data, f, default_flow_style=False)


def ensure_directory(path: str) -> Path:
    """Create directory if it doesn't exist.

    Args:
        path: Directory path.

    Returns:
        Path object.
    """
    dir_path = Path(path)
    dir_path.mkdir(parents=True, exist_ok=True)
    return dir_path
