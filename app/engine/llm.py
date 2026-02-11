"""Shared LLM client — used by graph, director, and other modules.

Centralizes the OpenAI-compatible client that talks to Gemini's API.
"""

from __future__ import annotations

import logging
import time

from openai import OpenAI

from app.config import settings

logger = logging.getLogger(__name__)


def get_llm_client() -> OpenAI:
    """Return a configured OpenAI client pointing at Gemini."""
    return OpenAI(
        api_key=settings.LLM_API_KEY,
        base_url=settings.LLM_BASE_URL,
    )


def llm_chat(messages: list[dict], model: str | None = None) -> str:
    """Call the LLM with retry logic for rate limits.

    Args:
        messages: OpenAI-format message list [{role, content}, ...].
        model: Override model name (defaults to settings.LLM_MODEL).

    Returns:
        The assistant's response text.
    """
    client = get_llm_client()
    max_retries = 3
    wait_times = [5, 15, 30]

    for attempt in range(max_retries + 1):
        try:
            response = client.chat.completions.create(
                model=model or settings.LLM_MODEL,
                messages=messages,
                temperature=0.7,
                max_tokens=500,
            )
            return response.choices[0].message.content or ""
        except Exception as e:
            error_str = str(e).lower()
            is_rate_limit = any(
                keyword in error_str
                for keyword in ["429", "rate", "quota", "resource"]
            )
            if attempt < max_retries and is_rate_limit:
                wait = wait_times[min(attempt, len(wait_times) - 1)]
                logger.warning(
                    f"Rate limited (attempt {attempt+1}/{max_retries}). "
                    f"Waiting {wait}s..."
                )
                time.sleep(wait)
            else:
                logger.error(f"LLM call failed: {e}")
                raise
