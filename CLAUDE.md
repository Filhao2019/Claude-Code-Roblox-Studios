# Roblox Game Studios

A team of agents for building Roblox games in Luau. Settings: `project.yaml`.

## Ground rules
- **The server is the authority.** Clients send intent; the server validates and computes.
- **Phone first.** Every feature works with touch, keyboard/mouse and gamepad.
- **Check, then claim.** Roblox changes faster than training data: see
  `docs/engine-reference/roblox-platform-facts.md`, the Creator Hub, or Studio MCP `http_get`.
- **Run it.** Anything a player sees is played in Studio before it is called done. Otherwise say NOT TESTED.
- **Files win in Rojo projects.** Edit `src/`, never the synced script in Studio.

## Collaboration protocol
Question, options, decision, draft, approval.
- Propose the plan and file list, and wait for a yes, before writing. Inside an approved story, keep going
  through its files without asking again.
- No commits, publishing, asset uploads or insertions, live data writes or deletions without the user's yes.
- A skipped question is not an answer.

## Token discipline
- Read by section and by path. Do not load whole design docs or the whole game tree.
- Spawn an agent only when a separate focus pays for itself.
- Keep `production/session-state/active.md` current: it survives compaction, the chat does not.

## Map
| Need | Read |
|---|---|
| Layout and code pattern | `.claude/docs/architecture.md` |
| Studio MCP and the verify loop | `.claude/docs/studio-mcp.md` |
| Rojo vs Script Sync | `.claude/docs/sync-workflows.md` |
| Remotes and exploits | `.claude/docs/security.md` |
| Saving data | `.claude/docs/data.md` |
| Purchases and policy | `.claude/docs/monetization-policy.md` |
| Performance, testing, teamwork | `.claude/docs/performance.md`, `testing.md`, `coordination.md` |

Path-scoped coding rules are in `.claude/rules/`. New here? Run `/start`, or `/prototype <your idea>`.
