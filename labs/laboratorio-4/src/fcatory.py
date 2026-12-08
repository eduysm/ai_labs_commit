""" Fábrica de proveedores, pasa variables de entorno a los adaptadores y extra info"""

import os

from providers.openai_adapter import OpenAIAdapter
from providers.anthropic_adapter import AnthropicAdapter

from src.exceptions import ConfigurationError


class ProviderFactory:

    def __init__(self):

        self._instances = {}

    def create(self, destination, settings):

        # Reutilizar cliente si ya existe
        if destination in self._instances:
            return self._instances[destination]

        provider_format = settings["format"]

        api_key_env = settings["api_key_env"]
        base_url_env = settings.get("base_url_env")

        # Obtener credenciales
        api_key = os.getenv(api_key_env)

        if not api_key:
            raise ConfigurationError(
                f"Missing environment variable: {api_key_env}"
            )

        base_url = (
            os.getenv(base_url_env)
            if base_url_env
            else None
        )

        if base_url_env and not base_url:
            raise ConfigurationError(
                f"Missing environment variable: {base_url_env}"
            )

        # Construir adaptador
        if provider_format == "openai":

            adapter = OpenAIAdapter(
                api_key=api_key,
                base_url=base_url,
            )

        elif provider_format == "anthropic":

            adapter = AnthropicAdapter(
                api_key=api_key,
                base_url=base_url,
            )

        else:

            raise ConfigurationError(
                f"Unsupported provider: {provider_format}"
            )

        self._instances[destination] = adapter

        return adapter