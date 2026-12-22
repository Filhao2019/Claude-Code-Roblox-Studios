"""PreToolUse for shell commands: stop commits that carry secrets or place files."""
import re
import subprocess

from common import ROOT, decide, payload

SECRET = re.compile(r"_\|WARNING:-DO-NOT-SHARE-THIS|\.ROBLOSECURITY\s*=\s*\S{20,}|"
                    r"discord(app)?\.com/api/webhooks/\d+/[\w-]+|x-api-key[\"']?\s*[:=]\s*[\"'][A-Za-z0-9+/=_-]{30,}")


def git(*args) -> str:
    result = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, timeout=10)
    return result.stdout.decode("utf-8", "replace")


def main() -> None:
    command = str(payload().get("tool_input", {}).get("command", ""))
    if re.search(r"versionType=Published", command):
        decide("ask", "This publishes a place to the live game.")
        return
    if not re.search(r"\bgit\b[^;&|\n]*\bcommit\b", command):
        return
    include_unstaged = bool(re.search(r"\bcommit\b[^;&|\n]*\s(-[a-zA-Z]*a[a-zA-Z]*|--all)\b", command)
                            or re.search(r"\bgit\s+add\b", command))
    refs = ["HEAD"] if include_unstaged else ["--cached"]
    names = git("diff", *refs, "--name-only", "--diff-filter=AM").splitlines()
    if any(re.search(r"\.(rbxl|rbxlx)$", n, re.I) or re.search(r"(^|/)\.env", n) for n in names):
        decide("deny", "Keep place files and .env files out of Git.")
        return
    added = "\n".join(l for l in git("diff", *refs, "-U0").splitlines() if l.startswith("+"))
    if SECRET.search(added):
        decide("deny", "The changes being committed contain what looks like a secret.")


if __name__ == "__main__":
    main()
