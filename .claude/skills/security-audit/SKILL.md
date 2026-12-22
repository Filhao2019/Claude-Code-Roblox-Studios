---
name: security-audit
description: "Audit every remote, purchase and inserted script for exploits."
argument-hint: "[scope]"
---

# /security-audit

Use `networking-security-engineer`.
1. Grep for OnServerEvent, OnServerInvoke, InvokeClient, require(<number>), loadstring, HttpService.
2. For each remote answer: rate limited? types and NaN checked? context checked? effect server computed?
3. Also scan the place (scripts may live outside `src/`) with `script_grep`.
4. Write `docs/architecture/security-audit-<date>.md`, worst first, with a concrete attack for each.
