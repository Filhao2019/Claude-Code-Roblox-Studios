"""PostToolUse for Write and Edit: point out Roblox mistakes in the file just written."""
import re
from pathlib import Path

from common import ROOT, emit, payload, strip_luau

CHECKS = [
    (r"(?<![\w.:])(wait|spawn|delay)\s*\(", "use task.wait / task.spawn / task.delay"),
    (r"Instance\.new\s*\([^()]*,", "do not pass a parent to Instance.new; set Parent last"),
    (r":InvokeClient\s*\(", "InvokeClient can hang or error the server; use RemoteEvents"),
    (r"\bloadstring\b", "loadstring is unsafe"),
    (r"\brequire\s*\(\s*\d", "require by asset id pulls unreviewed code"),
    (r"PromptProductPurchaseFinished", "never grant developer products from this; use a receipt handler"),
]


def findings(relative: str, source: str) -> list:
    code = strip_luau(source)
    found = []
    if not source.lstrip("\ufeff").startswith("--!strict"):
        found.append("line 1: add --!strict")
    for pattern, message in CHECKS:
        for match in re.finditer(pattern, code):
            found.append(f"line {code.count(chr(10), 0, match.start()) + 1}: {message}")
    parts = relative.split("/")
    if parts[:2] in (["src", "client"], ["src", "shared"]) and re.search(
            r"DataStoreService", strip_luau(source, keep_strings=True)):
        found.append("DataStoreService is server only")
    if parts[:2] == ["src", "server"] and re.search(r"OnServer(Event|Invoke)", code) \
            and not re.search(r"Validate|typeof|RateLimiter|Net\.on", code):
        found.append("remote handler with no visible validation or rate limit (.claude/docs/security.md)")
    return found


def main() -> None:
    raw = payload().get("tool_input", {}).get("file_path", "")
    if not str(raw).endswith((".luau", ".lua")):
        return
    path = Path(raw)
    path = path if path.is_absolute() else ROOT / path
    try:
        relative = path.resolve().relative_to(ROOT.resolve()).as_posix()
        source = path.read_text(encoding="utf-8", errors="replace")
    except (ValueError, OSError):
        return
    if not relative.startswith("src/"):
        return
    found = findings(relative, source)
    if found:
        emit("PostToolUse", additionalContext=f"Luau checks for {relative}:\n- " + "\n- ".join(found[:12]))


if __name__ == "__main__":
    main()
