"""5 example tools for the autonomous agent."""

import subprocess
import urllib.request
import urllib.parse
import re

# --- Tool Schemas (Claude tool_use format) ---

TOOLS = [
    {
        "name": "web_search",
        "description": "Search the web using DuckDuckGo. Returns top results.",
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Search query"}
            },
            "required": ["query"],
        },
    },
    {
        "name": "read_url",
        "description": "Fetch a URL and return its text content (HTML tags stripped).",
        "input_schema": {
            "type": "object",
            "properties": {
                "url": {"type": "string", "description": "URL to fetch"}
            },
            "required": ["url"],
        },
    },
    {
        "name": "run_python",
        "description": "Execute Python code and return stdout/stderr.",
        "input_schema": {
            "type": "object",
            "properties": {
                "code": {"type": "string", "description": "Python code to execute"}
            },
            "required": ["code"],
        },
    },
    {
        "name": "file_read",
        "description": "Read the contents of a file.",
        "input_schema": {
            "type": "object",
            "properties": {
                "path": {"type": "string", "description": "File path to read"}
            },
            "required": ["path"],
        },
    },
    {
        "name": "file_write",
        "description": "Write content to a file (creates or overwrites).",
        "input_schema": {
            "type": "object",
            "properties": {
                "path": {"type": "string", "description": "File path to write"},
                "content": {"type": "string", "description": "Content to write"},
            },
            "required": ["path", "content"],
        },
    },
]

# --- Tool Implementations ---


def web_search(query: str) -> str:
    """Search DuckDuckGo by scraping HTML results."""
    try:
        url = f"https://html.duckduckgo.com/html/?q={urllib.parse.quote(query)}"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=10) as resp:
            html = resp.read().decode("utf-8", errors="ignore")
        # Extract result snippets
        results = re.findall(r'class="result__snippet">(.*?)</a>', html, re.DOTALL)
        cleaned = [re.sub(r"<.*?>", "", r).strip() for r in results[:5]]
        return "\n\n".join(cleaned) if cleaned else "No results found."
    except Exception as e:
        return f"Search error: {e}"


def read_url(url: str) -> str:
    """Fetch URL and strip HTML tags."""
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=10) as resp:
            html = resp.read().decode("utf-8", errors="ignore")
        text = re.sub(r"<script.*?</script>", "", html, flags=re.DOTALL)
        text = re.sub(r"<style.*?</style>", "", text, flags=re.DOTALL)
        text = re.sub(r"<.*?>", " ", text)
        text = re.sub(r"\s+", " ", text).strip()
        return text[:5000]  # Limit output size
    except Exception as e:
        return f"Fetch error: {e}"


def run_python(code: str) -> str:
    """Execute Python code in a subprocess."""
    try:
        result = subprocess.run(
            ["python3", "-c", code],
            capture_output=True,
            text=True,
            timeout=30,
        )
        output = result.stdout + result.stderr
        return output.strip() if output.strip() else "(no output)"
    except subprocess.TimeoutExpired:
        return "Error: Code execution timed out (30s limit)."
    except Exception as e:
        return f"Execution error: {e}"


def file_read(path: str) -> str:
    """Read a file's contents."""
    try:
        with open(path, "r") as f:
            return f.read()
    except Exception as e:
        return f"Read error: {e}"


def file_write(path: str, content: str) -> str:
    """Write content to a file."""
    try:
        with open(path, "w") as f:
            f.write(content)
        return f"Successfully wrote {len(content)} chars to {path}"
    except Exception as e:
        return f"Write error: {e}"


# --- Tool Router ---

TOOL_MAP = {
    "web_search": lambda args: web_search(args["query"]),
    "read_url": lambda args: read_url(args["url"]),
    "run_python": lambda args: run_python(args["code"]),
    "file_read": lambda args: file_read(args["path"]),
    "file_write": lambda args: file_write(args["path"], args["content"]),
}


def execute_tool(name: str, args: dict) -> str:
    """Route a tool call to its implementation."""
    if name in TOOL_MAP:
        return TOOL_MAP[name](args)
    return f"Unknown tool: {name}"
