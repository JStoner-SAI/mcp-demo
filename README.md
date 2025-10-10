# MCP tools example

## Assumptions
- Using macOS
- Know how to install vscode, claude-desktop, python, pip, etc.
- Comfortable using terminal commands

## Setup virtual environment and install requirements
```
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

## To Run locally with inspector
```
mcp dev server.py
```

## Connecting with Claude Desktop
Add the following to `~/Library/Application Support/Claude/claude_desktop_config.json`
```
{
  "mcpServers": {
    "MCPDemo": {
      "command": "/opt/homebrew/bin/uv",
      "args": [
        "run",
        "--with",
        "mcp[cli]",
        "mcp",
        "run",
        "~/Repos/SAI/Technically_Speaking/MCP_Tools/mcp-demo/server.py"
      ]
    }
  }
}
```
Note: your path will likely be different

## Cleanup
You can run `deactivate` in the terminal to end the .venv virtual environment