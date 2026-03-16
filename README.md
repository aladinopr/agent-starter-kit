# Agent Starter Kit

**A minimal autonomous AI agent in ~100 lines of Python. No frameworks. No magic.**

An agent that thinks, uses tools, and gets things done — powered by Claude's `tool_use` API. Fork it, hack it, make it yours.

## What It Does

```
You give it a task
  → Claude decides what to do
    → It calls tools (search, code, files)
      → Results go back to Claude
        → Repeat until done
```

That's it. That's the whole architecture.

## Quick Start

```bash
# 1. Clone it
git clone https://github.com/your-username/agent-starter-kit.git
cd agent-starter-kit

# 2. Install the one dependency
pip install anthropic

# 3. Set your API key
export ANTHROPIC_API_KEY='sk-ant-...'

# 4. Run it
python agent.py "Search the web for the latest AI news and summarize it"
```

Or try the interactive examples:

```bash
python examples.py
```

## Built-in Tools

| Tool | What it does |
|------|-------------|
| `web_search` | Search DuckDuckGo |
| `read_url` | Fetch and read any URL |
| `run_python` | Execute Python code |
| `file_read` | Read local files |
| `file_write` | Write local files |

## Add Your Own Tools in 3 Steps

**1. Define the schema** (in `tools.py`):

```python
{
    "name": "my_tool",
    "description": "What it does",
    "input_schema": {
        "type": "object",
        "properties": {
            "param": {"type": "string", "description": "What this param is"}
        },
        "required": ["param"],
    },
}
```

**2. Write the function:**

```python
def my_tool(param: str) -> str:
    # Do the thing
    return "result"
```

**3. Add it to the router:**

```python
TOOL_MAP = {
    ...
    "my_tool": lambda args: my_tool(args["param"]),
}
```

Done. Claude will start using it automatically.

## Project Structure

```
agent.py     → The agent loop (the brain)
tools.py     → Tool definitions + implementations
examples.py  → Ready-to-run example tasks
```

## How It Works

The core loop is simple:

1. Send task + tool definitions to Claude
2. Claude responds with text or tool calls
3. If tool calls → execute them, send results back to Claude
4. If text only → task is done, return the answer
5. Repeat (max 15 steps)

No chains. No graphs. No prompt templates. Just a loop.

## About

Built by **Aladino Vazquez** at **[Innat8 Technologies](https://innat8.io)**, where we run 30+ agents in production.

This is the starting point we wish we had. Now it's yours.

## License

MIT — do whatever you want with it.
