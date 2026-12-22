---
name: dev-story
description: "Implement one story, then verify it."
argument-hint: "[story path]"
---

# /dev-story

1. Read the story and only the design sections it names. Set it In Progress and note it in
   `production/session-state/active.md`.
2. Pick the owner agent. Show the plan and files; get approval.
3. Implement. Add or update tests for pure logic.
4. `/check`, then `/playtest` if a player can see or feel the change.
5. Finish with `/story-done`.
