""" Lee config y verifica estructura """

import json
from pathlib import Path

from src.exceptions import ConfigurationError


class ConfigLoader:

    def __init__(self, config_path):
        self.config_path = Path(config_path)

    def load(self):

        try:
            with self.config_path.open(
                "r",
                encoding="utf-8"
            ) as file:

                config = json.load(file)

        except FileNotFoundError as exc:
            raise ConfigurationError(
                f"Configuration file not found: {self.config_path}"
            ) from exc

        except json.JSONDecodeError as exc:
            raise ConfigurationError(
                "Invalid JSON configuration"
            ) from exc

        if not isinstance(config, dict):
            raise ConfigurationError(
                "Configuration must be a JSON object"
            )

        if not isinstance(config.get("logical_models"), dict):
            raise ConfigurationError(
                "Missing or invalid logical_models"
            )

        if not isinstance(config.get("destinations"), dict):
            raise ConfigurationError(
                "Missing or invalid destinations"
            )

        return config