---
name: check
description: "Run format, lint, type check, build and unit tests and report each honestly."
---

# /check

Run each that is installed; report pass, fail or NOT RUN (tool missing):
1. `stylua --check src tests`
2. `selene src`
3. `rojo sourcemap default.project.json -o sourcemap.json` then `luau-lsp analyze` with Roblox
   definitions (`globalTypes.d.luau` from the luau-lsp release) and the sourcemap
4. `rojo build -o build/game.rbxl`
5. `lune run tests/run`
6. `python tools/validate_studio.py` if `.claude/` changed
