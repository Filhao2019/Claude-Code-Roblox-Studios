"""PreToolUse for Write and Edit: protect generated, binary and secret-bearing files."""
import re

from common import decide, payload, strings

SECRETS = [r"_\|WARNING:-DO-NOT-SHARE-THIS", r"\.ROBLOSECURITY\s*=\s*\S{20,}",
           r"discord(app)?\.com/api/webhooks/\d+/[\w-]+"]


def main() -> None:
    tool_input = payload().get("tool_input", {})
    path = str(tool_input.get("file_path", "")).replace("\\", "/")
    if re.search(r"(^|/)(Packages|ServerPackages|DevPackages)/", path):
        decide("deny", "Wally generates this folder. Change wally.toml and run `wally install`.")
    elif re.search(r"\.(rbxl|rbxlx|rbxm|rbxmx)$", path, re.I):
        decide("deny", "Place and model files are not hand-edited. Change them in Studio.")
    elif any(re.search(p, text) for p in SECRETS for text in strings(tool_input)):
        decide("deny", "This looks like a cookie or webhook secret. Keep it out of the repository.")


if __name__ == "__main__":
    main()
