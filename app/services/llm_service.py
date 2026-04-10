import logging
from typing import Any

import requests

from app.config import settings

logger = logging.getLogger(__name__)


class LLMServiceError(Exception):
    pass


def ask_llm(question: str, temperature: float = 0.2, max_tokens: int = 512) -> str:
    if not settings.llm_api_key:
        raise LLMServiceError("LLM_API_KEY is not configured")

    url = f"{settings.llm_base_url.rstrip('/')}/chat/completions"
    headers = {
        "Authorization": f"Bearer {settings.llm_api_key}",
        "Content-Type": "application/json",
    }
    payload: dict[str, Any] = {
        "model": settings.llm_model,
        "temperature": temperature,
        "max_tokens": max_tokens,
        "messages": [
            {
                "role": "system",
                "content": "You are a helpful AI assistant. Answer clearly and briefly.",
            },
            {
                "role": "user",
                "content": question,
            },
        ],
    }

    logger.info("Calling LLM model=%s", settings.llm_model)

    try:
        response = requests.post(
            url,
            headers=headers,
            json=payload,
            timeout=settings.llm_timeout,
        )
        response.raise_for_status()
    except requests.Timeout as exc:
        logger.exception("LLM request timeout")
        raise LLMServiceError("LLM request timed out") from exc
    except requests.RequestException as exc:
        logger.exception("LLM request failed")
        raise LLMServiceError(f"LLM request failed: {exc}") from exc

    data = response.json()

    try:
        return data["choices"][0]["message"]["content"].strip()
    except (KeyError, IndexError, TypeError) as exc:
        logger.exception("Invalid LLM response format: %s", data)
        raise LLMServiceError("Invalid LLM response format") from exc