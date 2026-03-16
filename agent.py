"""Minimal autonomous AI agent with Claude tool_use in ~100 lines."""

import os
import sys
import anthropic
from tools import TOOLS, execute_tool

DEFAULT_MODEL = "claude-sonnet-4-20250514"
MAX_STEPS = 15

SYSTEM_PROMPT = """You are an autonomous AI agent. You have access to tools to complete tasks.
Think step by step. Use tools as needed. When the task is complete, respond without tool calls."""


def run_agent(task: str, model: str = DEFAULT_MODEL, verbose: bool = True) -> str:
    """Run the agent loop: call Claude → execute tools → feed results back → repeat."""
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print("\n✗ ANTHROPIC_API_KEY not set.")
        print("  Get your key at: https://console.anthropic.com/settings/keys")
        print("  Then run: export ANTHROPIC_API_KEY='sk-ant-...'")
        sys.exit(1)

    client = anthropic.Anthropic(api_key=api_key)
    messages = [{"role": "user", "content": task}]

    if verbose:
        print(f"\n{'='*60}")
        print(f"Task: {task}")
        print(f"{'='*60}")

    for step in range(1, MAX_STEPS + 1):
        if verbose:
            print(f"\n--- Step {step}/{MAX_STEPS} ---")

        response = client.messages.create(
            model=model,
            max_tokens=4096,
            system=SYSTEM_PROMPT,
            tools=TOOLS,
            messages=messages,
        )

        # Collect text and tool calls from response
        tool_calls = [b for b in response.content if b.type == "tool_use"]
        text_blocks = [b.text for b in response.content if b.type == "text"]

        if text_blocks and verbose:
            print(f"Agent: {text_blocks[0][:200]}")

        # No tool calls = agent is done
        if not tool_calls:
            return "\n".join(text_blocks) if text_blocks else ""

        # Execute each tool call
        messages.append({"role": "assistant", "content": response.content})
        tool_results = []

        for tool_call in tool_calls:
            if verbose:
                print(f"  → {tool_call.name}({tool_call.input})")

            result = execute_tool(tool_call.name, tool_call.input)
            result_preview = result[:150] + "..." if len(result) > 150 else result

            if verbose:
                print(f"  ← {result_preview}")

            tool_results.append({
                "type": "tool_result",
                "tool_use_id": tool_call.id,
                "content": result,
            })

        messages.append({"role": "user", "content": tool_results})

    return "Agent reached maximum steps without completing the task."


if __name__ == "__main__":
    if len(sys.argv) > 1:
        task = " ".join(sys.argv[1:])
    else:
        task = input("Enter a task: ")
    print(run_agent(task))
