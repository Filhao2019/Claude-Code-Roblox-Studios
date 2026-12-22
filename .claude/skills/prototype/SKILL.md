---
name: prototype
description: "Turn an idea into a playable greybox in Roblox Studio: a few questions, a one-page brief, a build, then a verified playtest. Use when the user says 'make me a game' or wants to try a mechanic."
argument-hint: "[idea]"
---

# /prototype

## 1. Questions (one round)
Core action, goal, players per server, challenge, look. Offer a usual answer for each so "you pick" works.

## 2. Brief
Write `design/game-brief.md`: the user's own words kept as typed, hook, first minute, loop, features now,
features later, controls on phone / PC / gamepad. The user says "build it" or changes it.

## 3. Build
- Server-authoritative from the start, even in a prototype. Tuning values in `src/shared/Config.luau`.
- Code goes in `src/` (or through `multi_edit` when `sync: studio`). World is greybox parts via MCP,
  under a `Prototype` folder, so it can be removed cleanly.
- Feedback for every action (sound, motion or UI). No DataStore and no purchases in a prototype.

## 4. Check
Run `/check`, then `/playtest`. Fix what fails, once, and retest.

## 5. Handover
List every line of the brief as built, missing, broken or NOT TESTED. End with "Not yet played by a person."
Ask for PROCEED, CHANGE or KILL.
