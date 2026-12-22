---
name: start
description: "First-run onboarding: find out where the person is and send them to the right next skill. Use on a new project or 'where do I begin'."
---

# /start

1. Read `project.yaml`, list `design/` and `src/`. Do not assume the project is empty.
2. Ask one question with choices: a) make me a game from an idea, b) I need an idea, c) I have a design,
   d) I have an existing Roblox game.
3. Route: a → `/prototype`, b → `/brainstorm`, c → `/architecture` then `/create-stories`, d → `/adopt`.
4. If tools or MCP are not set up (`rojo --version` fails or no Studio is listed), run `/setup-project` first.
