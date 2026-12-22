"""SessionStart: a few lines of orientation."""
import shutil

from common import ROOT, managed_paths, setting


def main() -> None:
    sync = setting("sync", "rojo")
    print(f"Roblox Game Studios | sync: {sync} | review: {setting('review_mode', 'lean')}")
    if sync == "rojo":
        print("Rojo-managed (edit on disk): " + ", ".join(managed_paths()))
    missing = [tool for tool in ("rojo", "stylua", "selene") if not shutil.which(tool)]
    if missing:
        print("Not installed: " + ", ".join(missing) + " (/setup-project)")
    state = ROOT / "production/session-state/active.md"
    if state.is_file():
        print("Resume from production/session-state/active.md before doing anything else.")
    elif not (ROOT / "design/game-brief.md").is_file():
        print("No game brief yet: /start or /prototype <idea>.")


if __name__ == "__main__":
    main()
