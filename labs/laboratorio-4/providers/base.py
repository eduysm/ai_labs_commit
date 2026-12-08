from typing import Protocol
from dataclasses import dataclass


@dataclass
class LLMResponse:
    text: str
    stop_reason: str | None
    input_tokens: int
    output_tokens: int
    model: str
    destination: str


class BaseLLMProvider(Protocol):

    def generate_text(
        self,
        messages: list[dict],
        model: str,
        temperature: float = 0.0,
        max_tokens: int = 1000,
    ) -> LLMResponse:
        ...