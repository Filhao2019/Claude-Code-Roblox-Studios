---
paths:
  - "**/*.luau"
  - "**/*.lua"
---

# Luau
- First line `--!strict`. Export types; type every public function.
- `game:GetService` at the top. `task.wait/spawn/delay`, never the old `wait/spawn/delay`.
- Parent an instance last: set properties, then `.Parent`.
- Disconnect connections and clear per-player tables. Wrap yielding web calls in `pcall` with bounded retries.
