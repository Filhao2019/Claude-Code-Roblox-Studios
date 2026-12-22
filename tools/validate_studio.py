"""Check the studio itself: frontmatter, and every agent, skill and file path it refers to."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODELS = {"opus", "sonnet", "haiku", "inherit"}


def frontmatter(path: Path) -> dict:
    match = re.match(r"---\n(.*?)\n---\n", path.read_text(encoding="utf-8"), re.S)
    if not match:
        return {}
    return {k: v.strip().strip('"') for k, v in re.findall(r"^([\w-]+):[ \t]*(.*)$", match.group(1), re.M)}


def check() -> list:
    errors = []
    agents = sorted((ROOT / ".claude/agents").glob("*.md"))
    skills = sorted((ROOT / ".claude/skills").glob("*/SKILL.md"))
    names = {"agent": {a.stem for a in agents}, "skill": {s.parent.name for s in skills}}

    for path, expected in [(a, a.stem) for a in agents] + [(s, s.parent.name) for s in skills]:
        meta = frontmatter(path)
        rel = path.relative_to(ROOT).as_posix()
        if meta.get("name") != expected:
            errors.append(f"{rel}: name must be {expected}")
        if not meta.get("description"):
            errors.append(f"{rel}: missing description")
        if path in agents and (meta.get("model") not in MODELS or not meta.get("tools")):
            errors.append(f"{rel}: needs tools and a known model")

    documents = [ROOT / "CLAUDE.md", ROOT / "README.md", *(ROOT / ".claude").rglob("*.md")]
    hyphenated = {n for n in names["agent"] if "-" in n}
    suffixes = {n.rsplit("-", 1)[1] for n in hyphenated}
    for path in documents:
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(ROOT).as_posix()
        for skill in re.findall(r"`/([a-z][a-z-]+)(?: [^`]*)?`", text):
            if skill not in names["skill"]:
                errors.append(f"{rel}: unknown skill /{skill}")
        for token in re.findall(r"`([a-z]+(?:-[a-z]+)+)`", text):
            if token.rsplit("-", 1)[1] in suffixes and token not in hyphenated:
                errors.append(f"{rel}: unknown agent {token}")
        for ref in re.findall(r"`((?:\.claude|tools|docs/engine-reference)/[\w./-]+\.\w+)`", text):
            if not (ROOT / ref).exists():
                errors.append(f"{rel}: missing file {ref}")

    try:
        settings = json.loads((ROOT / ".claude/settings.json").read_text(encoding="utf-8"))
        for group in settings["hooks"].values():
            for entry in group:
                for hook in entry["hooks"]:
                    name = hook["command"].split()[-1]
                    if not (ROOT / ".claude/hooks" / f"{name}.py").exists():
                        errors.append(f"settings.json: missing hook {name}")
        json.loads((ROOT / "default.project.json").read_text(encoding="utf-8"))
    except (ValueError, KeyError, OSError) as problem:
        errors.append(f"configuration: {problem}")
    return errors


if __name__ == "__main__":
    problems = check()
    print("\n".join(problems) or "studio OK")
    sys.exit(1 if problems else 0)
