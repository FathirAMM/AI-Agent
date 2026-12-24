# 🤖 AI Agent: learning LangChain v1 agents

My notebooks from working through LangChain's *Agents 101*, plus a small **Personal Chef**
agent you can run in the terminal or in LangGraph Studio.

## What's inside

| Notebook | Topic |
|---|---|
| `notebook_01_create_agent.ipynb` | Foundation models (OpenAI, Anthropic, Gemini), `create_agent`, prompting techniques |
| `notebook_02_tools.ipynb` | Writing tools with `@tool`, adding a Tavily web-search tool |
| `notebook_03_short_memory.ipynb` | Short-term memory with a checkpointer and threads |
| `notebook_04_multimodal.ipynb` | Sending images and audio to an agent |
| `notebook_05_simple_project.ipynb` | Personal Chef: recipes from leftover ingredients |

All of them are in `LangChain/Agent 101/`.

## Setup

```bash
git clone https://github.com/FathirAMM/AI-Agent.git
cd AI-Agent
uv sync                        # or: pip install -r requirements.txt
cp .env.sample .env            # then add your keys
```

Keys used:

- `OPENAI_API_KEY`: needed for most notebooks and the Personal Chef
- `TAVILY_API_KEY`: web search (free tier at tavily.com)
- `ANTHROPIC_API_KEY`, `GOOGLE_API_KEY`: only for the model comparison in notebook 01
- `LANGSMITH_*`: optional tracing

## Run the Personal Chef

In the terminal:

```bash
uv run python main.py "eggs, rice, spinach, garlic"
```

In LangGraph Studio (visual graph and chat):

```bash
cd "LangChain/Agent 101"
uv run langgraph dev
```

Set `CHEF_MODEL` in `.env` to try another model (default `gpt-5-nano`).
More notes are in `LangChain/Agent 101/Langsmith_Studio.md`.

## Next ideas

- Long-term memory so the chef remembers dietary preferences
- A structured output schema for recipes (ingredients, steps, time)
- A small web UI on top of `main.py`
