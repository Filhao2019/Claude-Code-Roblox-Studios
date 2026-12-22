---
name: remote-contract
description: "Define remotes before writing them: arguments, validation, rate limits."
argument-hint: "[feature]"
---

# /remote-contract

Use `networking-security-engineer`. Update `docs/architecture/remotes.md` with one row per remote:
name, direction, reliable or unreliable, arguments with types and ranges, rate limit, server checks.
Then add the name to `src/shared/Net/Remotes.luau`.
