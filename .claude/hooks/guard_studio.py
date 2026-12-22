"""PreToolUse for Studio MCP tools. A safety net against mistakes, not a security boundary."""
import re

from common import decide, managed_paths, payload, setting, strings, strip_luau

DENY = [
    (r"\brequire\s*\(\s*\d", "require() by asset id runs code nobody has reviewed."),
    (r"\bloadstring\b", "loadstring runs text as code."),
    (r"\b(SavePlaceAsync|PublishPlaceAsync|PromptPublish)\b", "Publishing and saving places is the user's action."),
]
ASK = [
    (r"\b(SetAsync|UpdateAsync|IncrementAsync|RemoveAsync|RemoveVersionAsync)\b", "writes or deletes stored data"),
    (r"\bClearAllChildren\b", "deletes every child of an instance"),
    (r"\bDestroy\s*\(", "deletes instances"),
    (r"\b(PostAsync|RequestAsync|PublishAsync|TeleportAsync)\b", "reaches outside this Studio session"),
]


def main() -> None:
    data = payload()
    tool = str(data.get("tool_name", "")).rsplit("__", 1)[-1]
    values = list(strings(data.get("tool_input", {})))
    rojo = setting("sync", "rojo") == "rojo"

    if tool == "multi_edit" and rojo:
        for value in values:
            if "\n" in value:
                continue
            path = re.sub(r"^game\.", "", value.strip())
            for managed in managed_paths():
                if path == managed or path.startswith(managed + "."):
                    decide("deny", f"{path} is synced from disk by Rojo, so this edit would be overwritten. "
                                   "Edit the file under src/ instead (see default.project.json).")
                    return
    if tool != "execute_luau":
        return
    code = strip_luau("\n".join(values))
    for pattern, why in DENY:
        if re.search(pattern, code):
            decide("deny", why)
            return
    if rojo and re.search(r"\.Source\s*=[^=]|\bUpdateSourceAsync\b", code):
        decide("deny", "Scripts are synced from disk by Rojo. Edit the file under src/ instead.")
        return
    reasons = [why for pattern, why in ASK if re.search(pattern, code)]
    if reasons:
        decide("ask", "This Luau " + " and ".join(reasons) + ". Check it before it runs.")


if __name__ == "__main__":
    main()
