""" enrutador """

from src.exceptions import (
    UnknownModelError,
    UnknownDestinationError,
    ConfigurationError
)

class Router:

    def __init__(self, config):
        self.config = config

        self.logical_models = config["logical_models"]
        self.destinations = config["destinations"]

        self._validate_config()

    def _validate_config(self):

        for logical_model, routes in self.logical_models.items():

            if not isinstance(routes, list) or not routes:
                raise ConfigurationError(
                    f"Invalid routes for model: {logical_model}"
                )

            for route in routes:

                if not isinstance(route, dict):
                    raise ConfigurationError(
                        f"Invalid route in model: {logical_model}"
                    )

                destination = route.get("destination")
                model = route.get("model")

                if not destination or not model:
                    raise ConfigurationError(
                        f"Missing destination or model in: {logical_model}"
                    )

                if destination not in self.destinations:
                    raise ConfigurationError(
                        f"Unknown destination: {destination}"
                    )

        for destination, settings in self.destinations.items():

            if settings.get("format") not in ("openai", "anthropic"):
                raise ConfigurationError(
                    f"Unsupported provider format: {destination}"
                )

    def get_routes(self, logical_model):

        routes = self.logical_models.get(logical_model)

        if routes is None:
            raise UnknownModelError(
                f"Unknown logical model: {logical_model}"
            )

        return routes

    def get_destination(self, destination):

        settings = self.destinations.get(destination)

        if settings is None:
            raise UnknownDestinationError(
                f"Unknown destination: {destination}"
            )

        return settings