class LLMError(Exception):
    """Base exception for the LLM client."""


class ConfigurationError(LLMError):
    """Invalid or incomplete configuration."""


class UnknownModelError(LLMError):
    """Logical model does not exist."""


class UnknownDestinationError(LLMError):
    """Destination does not exist."""


class ProviderError(LLMError):
    """Generic provider error."""


class RetryableProviderError(ProviderError):
    """Temporary error that allows fallback."""


class InvalidRequestError(ProviderError):
    """Invalid request. Retrying elsewhere is not useful."""


class AuthenticationError(ProviderError):
    """Authentication or permission error."""


class AllDestinationsFailed(LLMError):

    def __init__(self, logical_model, errors):
        self.logical_model = logical_model
        self.errors = errors

        super().__init__(
            f"All destinations failed for model '{logical_model}'"
        )