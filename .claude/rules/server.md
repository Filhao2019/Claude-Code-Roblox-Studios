---
paths:
  - "src/server/**"
---

# Server
- The server owns game state. Validate every client input (see `.claude/docs/security.md`).
- Handle players who joined before your service started. Clean up on PlayerRemoving.
- Never `InvokeClient`.
