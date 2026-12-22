---
name: asset-vet
description: "Scan inserted models and packages for backdoor scripts before trusting them."
argument-hint: "[instance path]"
---

# /asset-vet

1. Read `scan.luau` in this skill's folder, set `ROOT` to the instance path, and run it with
   `execute_luau` in the Edit datamodel. It only reads.
2. Open every script it flags. A model that is meant to be decoration should contain no scripts at all.
3. Report findings. Remove anything only with the user's approval.
The scan is a heuristic: a clean result is not proof of safety.
