from openai import (
    OpenAI,
    APIError,
    APIConnectionError,
    APITimeoutError,
    RateLimitError,
    InternalServerError,
)

from providers.base import LLMResponse
from src.exceptions import RetryableProviderError
from utils.error_handler import translate_provider_error


class OpenAIAdapter:

    def __init__(self, api_key, base_url=None):

        self.client = OpenAI(
            api_key=api_key,
            base_url=base_url,
            max_retries=0,
        )

    def generate_text(
        self,
        messages,
        model,
        destination,
        temperature=0.0,
        max_tokens=1000,
    ) -> LLMResponse:

        try:

            response = self.client.chat.completions.create(
                model=model,
                messages=messages,
                temperature=temperature,
                max_tokens=max_tokens,
            )

        except (
            APIConnectionError,
            APITimeoutError,
            RateLimitError,
            InternalServerError,
        ) as exc:

            raise RetryableProviderError(
                f"OpenAI temporary error: {exc}"
            ) from exc

        except APIError as exc:

            translate_provider_error(exc)

        choice = response.choices[0]

        usage = response.usage

        return LLMResponse(
            text=choice.message.content or "",
            stop_reason=choice.finish_reason,
            input_tokens=usage.prompt_tokens if usage else 0,
            output_tokens=usage.completion_tokens if usage else 0,
            model=response.model,
            destination=destination,
        )