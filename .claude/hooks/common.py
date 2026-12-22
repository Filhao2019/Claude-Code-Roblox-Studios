"""Shared helpers for the studio hooks."""
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(os.environ.get("CLAUDE_PROJECT_DIR") or Path(__file__).resolve().parents[2])


def payload() -> dict:
    try:
        data = json.loads(sys.stdin.buffer.read().decode("utf-8", "replace") or "{}")
    except ValueError:
        return {}
    return data if isinstance(data, dict) else {}


def emit(event: str, **fields) -> None:
    print(json.dumps({"hookSpecificOutput": {"hookEventName": event, **fields}}))


def decide(decision: str, reason: str) -> None:
    """decision is 'deny' or 'ask'."""
    emit("PreToolUse", permissionDecision=decision, permissionDecisionReason=reason)


def setting(key: str, default: str) -> str:
    """A top-level scalar from project.yaml."""
    try:
        text = (ROOT / "project.yaml").read_text(encoding="utf-8")
    except OSError:
        return default
    match = re.search(rf"^{re.escape(key)}:[ \t]*([^#\r\n]*)", text, re.M)
    value = match.group(1).strip().strip("\"'") if match else ""
    return value or default


def managed_paths() -> list:
    """DataModel paths that Rojo fills from disk, e.g. 'ServerScriptService.Server'."""
    try:
        tree = json.loads((ROOT / "default.project.json").read_text(encoding="utf-8"))["tree"]
    except (OSError, ValueError, KeyError):
        return []
    found = []

    def walk(node, trail):
        if "$path" in node and trail:
            found.append(".".join(trail))
        for name, child in node.items():
            if not name.startswith("$") and isinstance(child, dict):
                walk(child, trail + [name])

    walk(tree, [])
    return found


def strings(value):
    """Every string anywhere inside a tool input."""
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for item in value.values():
            yield from strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from strings(item)


def strip_luau(source: str, keep_strings: bool = False) -> str:
    """Blank out comments (and by default string contents), keeping line numbers."""
    token = re.compile(
        r"""--\[(=*)\[.*?\]\1\]|--[^\n]*|\[(=*)\[.*?\]\2\]|"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*'|`(?:\\.|[^`\\])*`""",
        re.S,
    )

    def blank(match):
        text = match.group(0)
        newlines = "\n" * text.count("\n")
        if text.startswith("--"):
            return newlines
        return text if keep_strings else '""' + newlines

    return token.sub(blank, source)
