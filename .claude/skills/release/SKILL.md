---
name: release
description: "Prepare a publish: checks, audit, version notes, rollback plan. The user presses publish."
argument-hint: "[version]"
disable-model-invocation: true
---

# /release

1. `/check`, `/playtest` of the core loop, `/security-audit` if remotes changed, `/compliance-check`.
2. Data changes: show the migration test and confirm old saves load.
3. Write notes and a rollback step (which published version to restore from version history).
4. Hand over a checklist. Never publish or restart servers yourself.
