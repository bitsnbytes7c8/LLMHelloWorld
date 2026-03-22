# Hello World: LangChain agent + Ollama

A tiny [LangGraph](https://github.com/langchain-ai/langgraph) ReAct-style agent that calls tools, using a local model via [Ollama](https://ollama.com/) and [LangChain’s Ollama integration](https://python.langchain.com/docs/integrations/chat/ollama/).

## Prerequisites

- [Ollama](https://ollama.com/) running (e.g. `ollama serve` in the background).
- A model pulled, e.g. `ollama pull llama3.2` (or match `OLLAMA_MODEL` below).

## Setup

From this folder (`hello_world` if your repo root is one level up):

```bash
cd hello_world
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
source .venv/bin/activate
python hello_agent.py
```

Optional: pass a custom question as arguments:

```bash
python hello_agent.py What is 100 plus 7? Use the add tool.
```

Optional: use another local model:

```bash
export OLLAMA_MODEL=llama3.1
python hello_agent.py
```

## What it does

- Defines a single tool `add(a, b)` so the model must reason and call the tool for arithmetic you ask for.
- Uses `create_react_agent` with `ChatOllama` pointing at your Ollama server (default `http://localhost:11434`).

To point at a different Ollama host, set `OLLAMA_BASE_URL` (supported by `ChatOllama`).
