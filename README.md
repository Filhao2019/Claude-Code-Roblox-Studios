# Roblox Game Studios for Claude Code

A team of 26 agents, 37 skills and a set of safety hooks for building Roblox games in Luau,
working with your files (Rojo or Script Sync) and with Roblox Studio through its built-in MCP server.

A Roblox-only rebuild of [Claude Code Game Studios](https://github.com/Donchitos/Claude-Code-Game-Studios)
by Donchitos (MIT). The studio structure and the "you decide, agents do" approach come from there.
If the idea is useful to you, support the [original author](https://github.com/sponsors/Donchitos).

## Start

1. Clone this repository, then open Claude Code in its root.
2. Install [Rokit](https://github.com/rojo-rbx/rokit), then run `rokit install` and `wally install`.
3. In Studio: Assistant > `...` > Manage MCP Servers > **Enable Studio as MCP server**.
   Use Quick connect, or run `python tools/setup_mcp.py`.
4. Run `rojo serve` and connect the Rojo plugin in Studio.
5. Type `/start`, or `/prototype a tycoon where you run a night market`.

Needs Python 3.8+ and Bash (Git Bash on Windows) for the hooks.

## What makes it Roblox-specific

- **Server authority by default.** Remote contracts, validation and rate limits are part of the workflow.
- **Studio in the loop.** A `studio-operator` agent plays the game, reads the console and takes screenshots.
- **Hooks that know the traps.** Studio edits that Rojo would overwrite are blocked. `require(assetId)` and
  publishing from agent-run Luau are blocked. Data writes and deletes ask first. Luau files are checked for
  deprecated calls, missing `--!strict` and unvalidated remote handlers.
- **Current platform facts** with sources and a check date, because Roblox moves faster than model training.
- **Cheaper to run.** Shared rules live once in `CLAUDE.md`, and each agent gets only the tools it needs.

The hooks catch mistakes. They are not a security boundary: keep reviewing what agents do, and work on a
copy of anything live.

## The team

| Tier | Agents |
|---|---|
| Directors | creative-director, technical-director, producer |
| Leads | game-designer, lead-scripter, art-director, ux-lead, qa-lead |
| Code | server-scripter, client-scripter, ui-engineer, physics-engineer, networking-security-engineer, data-engineer, monetization-engineer, release-engineer |
| Studio and content | studio-operator, world-builder, technical-artist, audio-designer, narrative-writer |
| Quality and live | qa-tester, performance-analyst, economy-designer, liveops-designer, compliance-reviewer |

## Skills

| Stage | Skills |
|---|---|
| Start | `/start` `/setup-project` `/adopt` `/next-step` |
| Design | `/brainstorm` `/prototype` `/design-system` `/economy-design` |
| Architecture | `/architecture` `/adr` `/remote-contract` `/data-schema` |
| Build | `/create-stories` `/sprint-plan` `/dev-story` `/story-done` `/new-service` `/build-map` |
| Verify | `/check` `/playtest` `/playtest-report` `/code-review` `/security-audit` `/perf-audit` `/ui-audit` `/asset-vet` `/bug-report` |
| Ship | `/compliance-check` `/release` `/patch-notes` `/liveops-plan` |
| Teams | `/team-feature` `/team-ui` `/team-world` `/team-polish` |
| Wrap up | `/cut` `/retrospective` |

## Layout

```
src/server  src/client  src/shared     Luau (see .claude/docs/architecture.md)
tests/                                 pure-logic tests (lune run tests/run)
.claude/                               agents, skills, hooks, rules, docs
design/  docs/  production/            your game's documents
tools/                                 studio self-check, hook tests, MCP setup
```

## Status

- Verified: the studio self-check (`python tools/validate_studio.py`) and hook tests
  (`python -m unittest discover -s tools`).
- **Not verified:** the Luau starter code, `scan.luau` and the Rojo project have not been built, linted,
  type checked or run. The CI workflow does the first three and the tests when GitHub Actions is enabled.
  Nothing has been tried against a live Studio MCP connection.
