"""Add the Roblox Studio MCP server to .mcp.json for this operating system."""
import json
import sys
from pathlib import Path

SERVERS = {
    "win32": {"command": "cmd.exe", "args": ["/c", "%LOCALAPPDATA%\\Roblox\\mcp.bat"]},
    "darwin": {"command": "/Applications/RobloxStudio.app/Contents/MacOS/StudioMCP"},
}


def main() -> int:
    server = SERVERS.get(sys.platform)
    if not server:
        print("Roblox Studio runs on Windows and macOS only. Nothing written.")
        return 1
    path = Path(__file__).resolve().parents[1] / ".mcp.json"
    config = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    config.setdefault("mcpServers", {})["Roblox_Studio"] = server
    path.write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {path}. Enable the server in Studio, then restart Claude Code.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
