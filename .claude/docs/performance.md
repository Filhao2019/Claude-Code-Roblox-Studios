# Performance

Phones are the target that matters. Set budgets before building:

| Budget | Starting point (tune per game) |
|---|---|
| Frame | 60 fps on a mid phone; server Heartbeat near 60 |
| Per-frame scripts | No full-tree scans, no allocation in RenderStepped loops |
| Network | Events on change, not every frame; batch; unreliable events for cosmetics |
| World | StreamingEnabled on; anchored by default; reuse meshes and textures |

Measure with the MicroProfiler, Developer Console (F9) memory and network tabs, and device testing.
Studio on a PC is not evidence for a phone.
