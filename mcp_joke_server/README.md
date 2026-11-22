# Joke MCP server

Stdio MCP server exposing one tool, `random_joke`, which returns a random joke.

## Setup (PowerShell)

```powershell
cd mcp_joke_server
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python -m pytest
```

## Client config

```json
{
  "mcpServers": {
    "joke": {
      "command": "C:\\fmfi\\AI4SE_Labs_2026\\mcp_joke_server\\.venv\\Scripts\\python.exe",
      "args": ["C:\\fmfi\\AI4SE_Labs_2026\\mcp_joke_server\\server.py"]
    }
  }
}
```
