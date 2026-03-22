"""Agent tools: add new modules under this package and register them in `get_agent_tools`."""

from __future__ import annotations

from collections.abc import Sequence

from langchain_core.tools import BaseTool

from tools.add import add


def get_agent_tools() -> Sequence[BaseTool]:
    """Tools passed to the ReAct agent. Extend this list as you add modules."""
    return [add]


__all__ = ["add", "get_agent_tools"]
