"""OpenRouter-backed LLM client for the job search assistant."""

from __future__ import annotations

import os
from typing import Any, TypeVar

from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel

DEFAULT_TIMEOUT = 60.0
DEFAULT_MAX_RETRIES = 2

T = TypeVar("T", bound=BaseModel)


class MissingConfigError(RuntimeError):
    """Raised when a required environment variable is absent or empty."""


class StructuredOutputError(RuntimeError):
    """Raised when the model returns no usable structured payload."""


class LLMClient:
    """Thin wrapper over the OpenAI SDK pointed at OpenRouter.

    Owns configuration, one reusable HTTP client, and the two call shapes the
    agent needs: schema-validated extraction and plain text completion.
    """

    def __init__(
        self,
        *,
        api_key: str | None = None,
        base_url: str | None = None,
        model: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        max_retries: int = DEFAULT_MAX_RETRIES,
    ) -> None:
        load_dotenv()

        api_key = api_key or os.environ.get("OPENROUTER_API_KEY")
        base_url = base_url or os.environ.get("OPENROUTER_BASE_URL")

        if not api_key:
            raise MissingConfigError(
                "OPENROUTER_API_KEY is not set. Add it to .env or pass api_key=..."
            )
        if not base_url:
            # Without this the SDK silently falls back to api.openai.com and
            # ships an OpenRouter key to the wrong host.
            raise MissingConfigError(
                "OPENROUTER_BASE_URL is not set. Add it to .env or pass base_url=..."
            )

        self.base_url = base_url
        self.model = model or os.environ.get("MODEL")

        # Built once: reusing the client keeps the connection pool alive across calls.
        # The key is handed to the SDK and deliberately not stored on self.
        self.client = OpenAI(
            api_key=api_key,
            base_url=base_url,
            timeout=timeout,
            max_retries=max_retries,
        )

    def __repr__(self) -> str:
        return f"LLMClient(model={self.model!r}, base_url={self.base_url!r})"

    @staticmethod
    def _messages(system: str, user: str) -> list[dict[str, str]]:
        return [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ]

    def complete_structured(
        self,
        *,
        system: str,
        user: str,
        schema: type[T],
        model: str | None = None,
        temperature: float | None = None,
    ) -> T:
        """Call the model and return its reply validated against `schema`.

        Requires a model whose provider supports JSON schema structured output.
        """
        kwargs: dict[str, Any] = {}
        if temperature is not None:
            kwargs["temperature"] = temperature

        response = self.client.chat.completions.parse(
            model=model or self.model,
            messages=self._messages(system, user),
            response_format=schema,
            **kwargs,
        )

        choice = response.choices[0]
        message = choice.message

        if getattr(message, "refusal", None):
            raise StructuredOutputError(f"Model refused the request: {message.refusal}")

        # message.parsed returns parsed Pydantic object
        if message.parsed is None:
            raise StructuredOutputError(
                "Model returned no parsed {} (finish_reason={!r}).".format(
                    schema.__name__, choice.finish_reason
                )
            )

        return message.parsed

    def complete_text(
        self,
        *,
        system: str,
        user: str,
        model: str | None = None,
        temperature: float | None = None,
    ) -> str:
        """Call the model and return its reply as plain text."""
        kwargs: dict[str, Any] = {}
        if temperature is not None:
            kwargs["temperature"] = temperature

        response = self.client.chat.completions.create(
            model=model or self.model,
            messages=self._messages(system, user),
            **kwargs,
        )

        content = response.choices[0].message.content
        return content or ""
