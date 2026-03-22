"""
Minimal LangChain + LangGraph agent backed by a configurable chat model.

Requires Ollama running (`ollama serve`) and a pulled model when using the default
`models` backend, e.g. `ollama pull llama3.2`. Override the model with env
`OLLAMA_MODEL` (default: llama3.2).
"""

from __future__ import annotations

import sys

from langchain_core.messages import HumanMessage
from langgraph.prebuilt import create_react_agent

from models import get_chat_model
from tools import get_agent_tools


def main() -> None:
    question = " ".join(sys.argv[1:]) or "What is 17 plus 25? Use the add tool."

    llm = get_chat_model()
    agent = create_react_agent(llm, list(get_agent_tools()))

    result = agent.invoke(
        {"messages": [HumanMessage(content=question)]},
        config={"recursion_limit": 12},
    )

    messages = result["messages"]
    last = messages[-1]
    content = getattr(last, "content", str(last))
    print(content)


if __name__ == "__main__":
    main()
