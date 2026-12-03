import os

from anthropic import Anthropic, AnthropicError


MODEL_ENV = "ANTHROPIC_MODEL"


class ProviderError(RuntimeError):
    """A provider failure outside JSON validation."""


class ProviderStopError(ProviderError):
    def __init__(self, stop_reason):
        self.stop_reason = stop_reason
        super().__init__(
            f"Provider stopped with {stop_reason}")


def chat(messages,
         system=None,
         max_tokens=1024) -> str:
    model = os.environ.get(MODEL_ENV)
    if not model:
        raise ProviderError(
            f"Set {MODEL_ENV} to a supported model"
        )

    request = {
        "model": model,
        "messages": messages,
        "max_tokens": max_tokens,
    }
    if system is not None:
        request["system"] = system

    try:
        client = Anthropic()
        message = client.messages.create(**request)
    except (AnthropicError, TypeError) as e:
        # The SDK raises TypeError when it finds
        # no API key or other credential.
        raise ProviderError(
            f"Provider request failed: {e}") from e

    if message.stop_reason != "end_turn":
        raise ProviderStopError(message.stop_reason)

    for block in message.content:
        if block.type == "text":
            return block.text
    raise ProviderError("Model returned no text")
