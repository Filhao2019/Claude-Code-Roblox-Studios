---
name: setup-project
description: "Set up the Roblox toolchain, sync workflow and Studio MCP connection, and record them in project.yaml."
argument-hint: "[rojo|script-sync|studio]"
---

# /setup-project

1. Ask which workflow (see `.claude/docs/sync-workflows.md`) unless given as the argument. Default `rojo`.
2. Toolchain: check `rokit --version`. If missing, give the install link https://github.com/rojo-rbx/rokit
   and let the user install it. Then `rokit install`, and `wally install` if packages are wanted.
3. MCP: have the user enable it in Studio, then Quick connect or `python tools/setup_mcp.py`
   (see `.claude/docs/studio-mcp.md`). Verify with `list_roblox_studios`.
4. For rojo: `rojo build -o build/game.rbxl` must succeed; the user opens it and connects the Rojo plugin.
5. Write `sync`, `targets` and `review_mode` to `project.yaml`.
6. Report each item as working, not working (with the error) or not checked.
