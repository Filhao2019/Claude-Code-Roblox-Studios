"""Run each hook the way Claude Code does: JSON on stdin, decision on stdout."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
HOOKS = REPO / ".claude/hooks"


class HookTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        for name in ("project.yaml", "default.project.json"):
            shutil.copy(REPO / name, self.root / name)

    def tearDown(self):
        self.tmp.cleanup()

    def run_hook(self, name, tool_name="", **tool_input):
        result = subprocess.run(
            [sys.executable, str(HOOKS / f"{name}.py")],
            input=json.dumps({"tool_name": tool_name, "tool_input": tool_input}),
            capture_output=True, text=True, check=True,
            env={**os.environ, "CLAUDE_PROJECT_DIR": str(self.root)},
        )
        return json.loads(result.stdout)["hookSpecificOutput"] if result.stdout.startswith("{") else None

    def decision(self, *args, **kwargs):
        out = self.run_hook(*args, **kwargs)
        return out and out.get("permissionDecision")

    def studio(self, tool, **kwargs):
        return self.decision("guard_studio", f"mcp__Roblox_Studio__{tool}", **kwargs)

    def test_blocks_studio_edit_of_synced_script(self):
        self.assertEqual(self.studio("multi_edit", file_path="game.ServerScriptService.Server.Services.X"), "deny")

    def test_allows_studio_edit_outside_rojo(self):
        self.assertIsNone(self.studio("multi_edit", file_path="game.Workspace.Door.Script"))

    def test_allows_studio_edit_without_rojo(self):
        (self.root / "project.yaml").write_text("sync: studio\n")
        self.assertIsNone(self.studio("multi_edit", file_path="game.ServerScriptService.Server.X"))

    def test_luau_rules(self):
        self.assertEqual(self.studio("execute_luau", code="require(12345)"), "deny")
        self.assertEqual(self.studio("execute_luau", code='store:SetAsync("a", 1)'), "ask")
        self.assertEqual(self.studio("execute_luau", code="workspace.Model:Destroy()"), "ask")
        self.assertEqual(self.studio("execute_luau", code='script.Source = "x"'), "deny")
        self.assertIsNone(self.studio("execute_luau", code="print(#workspace:GetChildren()) -- Destroy()"))
        self.assertIsNone(self.studio("execute_luau", code='print("SetAsync")'))

    def test_write_guard(self):
        self.assertEqual(self.decision("guard_write", file_path="Packages/x.luau", content=""), "deny")
        self.assertEqual(self.decision("guard_write", file_path="game.rbxl", content=""), "deny")
        hook = "https://discord.com/api/webhooks/1234/" + "a" * 20
        self.assertEqual(self.decision("guard_write", file_path="src/a.luau", content=hook), "deny")
        self.assertIsNone(self.decision("guard_write", file_path="src/a.luau", content="return 1"))

    def write(self, relative, source):
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(source)
        out = self.run_hook("check_luau", "Write", file_path=str(path))
        return out["additionalContext"] if out else ""

    def test_luau_check(self):
        report = self.write("src/server/a.luau", "wait(1)\nremote.OnServerEvent:Connect(f)\n")
        for expected in ("--!strict", "line 1: use task.wait", "no visible validation"):
            self.assertIn(expected, report)
        self.assertIn("server only", self.write("src/client/b.luau", '--!strict\ngame:GetService("DataStoreService")\n'))
        self.assertEqual(self.write("src/shared/c.luau", "--!strict\ntask.wait(1) -- wait(2)\n"), "")

    def test_starter_code_is_clean(self):
        for path in (REPO / "src").rglob("*.luau"):
            relative = path.relative_to(REPO).as_posix()
            self.assertEqual(self.write(relative, path.read_text()), "", relative)

    def test_commit_guard(self):
        def git(*args):
            subprocess.run(["git", *args], cwd=self.root, check=True, capture_output=True)

        git("init", "-q")
        git("-c", "user.email=a@b.c", "-c", "user.name=t", "commit", "-qm", "init", "--allow-empty")
        (self.root / "leak.txt").write_text(".ROBLOSECURITY=" + "A" * 40)
        git("add", "leak.txt")
        self.assertEqual(self.decision("guard_bash", "Bash", command="git commit -m x"), "deny")
        git("rm", "-q", "--cached", "leak.txt")
        self.assertIsNone(self.decision("guard_bash", "Bash", command="git commit -m x"))
        self.assertIsNone(self.decision("guard_bash", "Bash", command="git status"))


if __name__ == "__main__":
    unittest.main()
