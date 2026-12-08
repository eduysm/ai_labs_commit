""" Cliente de los LLM abstraido de la API o proveedor"""

import time
import random

from src.exceptions import (
    RetryableProviderError,
    AllDestinationsFailed,
)


class LLMClient:

    def __init__(
        self,
        router,
        provider_factory,
        fallback_delay=0.5,
    ):

        self.router = router
        self.provider_factory = provider_factory
        self.fallback_delay = fallback_delay

    def generate(
        self,
        logical_model,
        messages,
        temperature=0.0,
        max_tokens=1000,
    ):

        routes = self.router.get_routes(logical_model)

        errors = []

        for index, route in enumerate(routes):

            destination = route["destination"]
            model = route["model"]

            settings = self.router.get_destination(destination)

            adapter = self.provider_factory.create(
                destination,
                settings,
            )

            try:

                response = adapter.generate_text(
                    messages=messages,
                    model=model,
                    destination=destination,
                    temperature=temperature,
                    max_tokens=max_tokens,
                )

                return response

            except RetryableProviderError as exc:

                errors.append({
                    "destination": destination,
                    "error": exc,
                })

                if index < len(routes) - 1:

                    delay = (
                        self.fallback_delay * (2 ** index)
                        + random.uniform(0, 0.25)
                    )

                    time.sleep(delay)

        raise AllDestinationsFailed(
            logical_model=logical_model,
            errors=errors,
        )
