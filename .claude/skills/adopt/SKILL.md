---
name: adopt
description: "Bring an existing Roblox game into this studio without breaking it."
argument-hint: "[place name or path]"
---

# /adopt

1. Ask the user to publish or save a backup copy first. Work on the copy.
2. Survey read-only through MCP: `search_game_tree`, `script_grep` for RemoteEvent, DataStore,
   ProcessReceipt, BindReceiptHandler, `require(` with numbers, loadstring.
3. Write `docs/architecture/existing-game.md`: structure, systems, data keys, remotes, risks.
4. Recommend a sync workflow. Existing games usually start with `script-sync`; `rojo syncback`
   (Rojo 7.7+) is the path to Rojo. Mind the naming differences in `.claude/docs/sync-workflows.md`.
5. Do not restructure, rename data keys or delete anything as part of adoption.
6. Offer `/security-audit` and `/check`.
