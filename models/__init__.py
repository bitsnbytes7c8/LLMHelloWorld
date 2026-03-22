"""Chat model factory. Import `get_chat_model` from here so callers stay provider-agnostic."""

from models.ollama import get_chat_model

__all__ = ["get_chat_model"]
