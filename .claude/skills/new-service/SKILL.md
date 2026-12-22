---
name: new-service
description: "Scaffold a server service or client controller following the project pattern."
argument-hint: "[server|client] [Name]"
---

# /new-service

Create `src/server/Services/<Name>Service.luau` or `src/client/Controllers/<Name>Controller.luau`:

```lua
--!strict
local Players = game:GetService("Players")

local Service = {}

function Service.init() end

function Service.start() end

return Service
```
Delete the `Players` line if unused. The bootstrap loads every ModuleScript in these folders.
