---
name: playtest
description: "Verify behaviour by playing the game in Studio through MCP."
argument-hint: "[what to verify]"
---

# /playtest

Spawn `studio-operator` with the acceptance criteria, following the verify loop in
`.claude/docs/studio-mcp.md`. Test with two clients (ask the user to start a multiplayer test) when
players interact. Save the result to `production/qa/evidence/`.
