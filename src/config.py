"""Configuration management for the data science project."""

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Optional

import yaml
from dotenv import load_dotenv


# Load environment variables from .env file
load_dotenv()


@dataclass
class DataConfig:
    """Data configuration."""

    raw_path: str = "data/raw"
    processed_path: str = "data/processed"

    def __post_init__(self) -> None:
        """Create directories if they don't exist."""
        Path(self.raw_path).mkdir(parents=True, exist_ok=True)
        Path(self.processed_path).mkdir(parents=True, exist_ok=True)


@dataclass
class ModelConfig:
    """Model configuration."""

    test_size: float = 0.2
    validation_size: float = 0.1
    random_state: int = 42
    max_iter: int = 1000


@dataclass
class TrainingConfig:
    """Training configuration."""

    batch_size: int = 32
    epochs: int = 100
    learning_rate: float = 0.001
    validation_split: float = 0.1


@dataclass
class LoggingConfig:
    """Logging configuration."""

    level: str = "INFO"
    format: str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    file: str = "logs/app.log"


@dataclass
class Config:
    """Main configuration object."""

    data: DataConfig
    model: ModelConfig
    training: TrainingConfig
    logging: LoggingConfig
    environment: str = "development"

    @classmethod
    def from_yaml(cls, config_path: str = "config/config.yaml") -> "Config":
        """Load configuration from YAML file and environment variables.

        Args:
            config_path: Path to configuration file.

        Returns:
            Config instance with merged values.
        """
        # Load from YAML
        with open(config_path) as f:
            config_dict = yaml.safe_load(f)

        # Override with environment variables
        config_dict = cls._apply_env_overrides(config_dict)

        # Create nested dataclasses
        return cls(
            data=DataConfig(**config_dict.get("data", {})),
            model=ModelConfig(**config_dict.get("model", {})),
            training=TrainingConfig(**config_dict.get("training", {})),
            logging=LoggingConfig(**config_dict.get("logging", {})),
            environment=config_dict.get("environment", "development"),
        )

    @staticmethod
    def _apply_env_overrides(config_dict: dict[str, Any]) -> dict[str, Any]:
        """Apply environment variable overrides to config dictionary.

        Environment variables should be prefixed with CONFIG_ and use
        double underscores for nested keys.
        Example: CONFIG_DATA__RAW_PATH=/custom/path

        Args:
            config_dict: Configuration dictionary to update.

        Returns:
            Updated configuration dictionary.
        """
        for key, value in os.environ.items():
            if key.startswith("CONFIG_"):
                # Remove CONFIG_ prefix and convert to lowercase
                config_key = key[7:].lower()

                # Handle nested keys (double underscore)
                if "__" in config_key:
                    parts = config_key.split("__")
                    section = parts[0]
                    key_name = parts[1]

                    if section not in config_dict:
                        config_dict[section] = {}

                    config_dict[section][key_name] = value
                else:
                    config_dict[config_key] = value

        return config_dict


def get_config(config_path: Optional[str] = None) -> Config:
    """Get configuration instance.

    Args:
        config_path: Optional path to configuration file.

    Returns:
        Config instance.
    """
    path = config_path or os.environ.get("CONFIG_PATH", "config/config.yaml")
    return Config.from_yaml(path)
