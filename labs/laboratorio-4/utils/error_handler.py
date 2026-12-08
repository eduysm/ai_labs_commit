from src.exceptions import (
    RetryableProviderError,
    InvalidRequestError,
    AuthenticationError,
    ProviderError
)


def translate_provider_error(error):

    status_code = getattr(error, "status_code", None)

    # Errores temporales
    if (
        isinstance(status_code, int)
        and status_code in (408, 429, 500, 502, 503, 504)
    ):
        raise RetryableProviderError(
            f"Temporary provider error: {error}"
        ) from error

    # autenticación
    if status_code in (401, 403):
        raise AuthenticationError(
            f"Authentication failed: {error}"
        ) from error

    # petición
    if status_code == 400:
        raise InvalidRequestError(
            f"Invalid request: {error}"
        ) from error

    # Cualquier otro error conocido del SDK
    raise ProviderError(
        f"Provider error: {error}"
    ) from error