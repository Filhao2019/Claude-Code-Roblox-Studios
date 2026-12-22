# Project layout and code architecture

| Disk | In Studio | Holds |
|---|---|---|
| `src/server/` | `ServerScriptService.Server` | Authoritative logic, data, monetization |
| `src/client/` | `StarterPlayer.StarterPlayerScripts.Client` | Input, camera, effects, UI |
| `src/shared/` | `ReplicatedStorage.Shared` | Types, config, pure logic, net contract |
| `Packages/`, `ServerPackages/` | ReplicatedStorage / ServerScriptService | Wally output. Never edit. |

`default.project.json` is the truth for the mapping. Clients can read everything in
ReplicatedStorage, so secrets and anti-cheat thresholds stay on the server.

## Pattern

- One bootstrap script per side (`init.server.luau`, `init.client.luau`). Everything else is a ModuleScript.
- Server modules are **services** (`src/server/Services/*Service.luau`); client modules are **controllers**
  (`src/client/Controllers/*Controller.luau`). Each may export `init()` then `start()`.
- `init` wires dependencies and must not yield; `start` begins work.
- Rules that can be tested without Roblox go in pure modules under `src/shared/` with no service calls.
- Tag-driven behaviour (CollectionService) instead of a script inside every part. It survives streaming.
- Tuning values live in `src/shared/Config.luau` (public) or `src/server/Config/` (hidden).
