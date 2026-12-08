from anthropic import (
    Anthropic,
    APIError,
    APIConnectionError,
    APITimeoutError,
    RateLimitError,
    InternalServerError,
)

from providers.base import LLMResponse
from src.exceptions import RetryableProviderError
from utils.error_handler import translate_provider_error


class AnthropicAdapter:

    def __init__(self, api_key, base_url=None):

        self.client = Anthropic(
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

        system_messages = [
            msg["content"]
            for msg in messages
            if msg["role"] == "system"
        ]

        request_messages = [
            msg
            for msg in messages
            if msg["role"] != "system"
        ]

        kwargs = {}

        if system_messages:
            kwargs["system"] = "\n\n".join(system_messages)

        try:

            response = self.client.messages.create(
                model=model,
                messages=request_messages,
                #temperature=temperature,
                max_tokens=max_tokens,
                **kwargs,
            )

        except (
            APIConnectionError,
            APITimeoutError,
            RateLimitError,
            InternalServerError,
        ) as exc:

            raise RetryableProviderError(
                f"Anthropic temporary error: {exc}"
            ) from exc

        except APIError as exc:

            translate_provider_error(exc)

        text = "".join(
            block.text
            for block in response.content
            if block.type == "text"
        )

        return LLMResponse(
            text=text,
            stop_reason=response.stop_reason,
            input_tokens=response.usage.input_tokens,
            output_tokens=response.usage.output_tokens,
            model=response.model,
            destination=destination,
        )
