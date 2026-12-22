# How the studio works together

```
Directors   creative-director · technical-director · producer                     (opus)
Leads       game-designer · lead-scripter · art-director · ux-lead · qa-lead
Specialists server/client/ui/physics scripting · networking-security · data ·
            monetization · economy · world-builder · technical-artist · audio ·
            narrative · studio-operator · performance · qa · liveops ·
            compliance · release                                                  (sonnet)
```

- Directors decide, leads design, specialists build.
- Spawn an agent only when its separate focus is worth the tokens. Small changes: the main session does it.
- Give a subagent file paths and section names, not pasted documents.
- Parallel is fine for reading and for separate folders. Studio writes are always one at a time.
- Disagreements go up: design to creative-director, technical to technical-director.

`review_mode` in project.yaml: `solo` (no director reviews), `lean` (at milestones, default),
`full` (every design and architecture decision).
