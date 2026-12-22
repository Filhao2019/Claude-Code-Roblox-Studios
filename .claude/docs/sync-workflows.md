# Sync workflows (`sync:` in project.yaml)

| Value | Source of truth | Agents edit | Choose when |
|---|---|---|---|
| `rojo` (default) | Git for code, the place for world and UI | files in `src/` | New projects, reviews, CI |
| `script-sync` | The place; Git mirrors scripts | synced files | Existing games, Team Create |
| `studio` | The place only | `multi_edit` through MCP | Quick experiments; no Git history of code |

## Naming differs between the tools

| File | Rojo (default settings) | Studio Script Sync |
|---|---|---|
| `x.server.luau` | Script | Script, RunContext Server |
| `x.client.luau` | **LocalScript** | **Script, RunContext Client** |
| `x.local.luau` | not the LocalScript suffix | LocalScript |
| `x.luau` | ModuleScript | ModuleScript |
| `dir/init.*.luau` | script with children | script with children |

Moving from Script Sync to Rojo (or back) therefore means checking every client script.

Never run both tools on the same folder. In a shared Team Create session, two people syncing the same
scripts overwrite each other: sync into personal dev places and merge through Git.
