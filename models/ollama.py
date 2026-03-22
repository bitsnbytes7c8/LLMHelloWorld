"""Ollama-backed chat model. Swap `get_chat_model` in `models/__init__.py` to use another provider."""

from __future__ import annotations

import os

from langchain_core.language_models.chat_models import BaseChatModel
from langchain_ollama import ChatOllama


def get_chat_model() -> BaseChatModel:
    """Return a LangChain chat model talking to a local or remote Ollama server.

    Environment:
        OLLAMA_MODEL — model name (default: llama3.2).
        OLLAMA_BASE_URL — optional explicit API base URL for ChatOllama.
        OLLAMA_HOST — read by the Ollama Python client when OLLAMA_BASE_URL is unset.
    """
    model_name = os.environ.get("OLLAMA_MODEL", "llama3.2")
    base_url = os.environ.get("OLLAMA_BASE_URL")
    kwargs: dict = {"model": model_name, "temperature": 0}
    if base_url:
        kwargs["base_url"] = base_url
    return ChatOllama(**kwargs)
