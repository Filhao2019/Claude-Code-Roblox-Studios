# Player data

- Use a session-locked library: **ProfileStore** (`lm-loleris/profilestore` in `wally.toml`).
- Studio testing uses a separate store name (or ProfileStore's mock), never live keys.
- If loading fails, do not let the player play on a blank save that later overwrites the real one.
- Version every save (`schemaVersion`). Migrations are pure functions with tests.
- Save on leave, on shutdown (`game:BindToClose`) and periodically; the library handles most of this.
- Trading and gifting: both sides change in one server, from locked profiles, with an id logged so it
  cannot be applied twice.
- MemoryStore for short-lived cross-server state; MessagingService is best-effort.
- Honour right-to-erasure requests: know every key that holds a user's data.

Shape of a load with ProfileStore (check the library's docs for the current API):

```lua
local ProfileStore = require(game:GetService("ServerScriptService").ServerPackages.ProfileStore)
local store = ProfileStore.New("PlayerData_v1", { schemaVersion = 1, coins = 0 })

local profile = store:StartSessionAsync(`user_{player.UserId}`, {
	Cancel = function() return player.Parent ~= game:GetService("Players") end,
})
if not profile then
	player:Kick("Your data could not be loaded. Please rejoin.")
	return
end
profile:AddUserId(player.UserId)
profile:Reconcile()
profile.OnSessionEnd:Connect(function() player:Kick("Your data session ended. Please rejoin.") end)
-- on PlayerRemoving: profile:EndSession()
```
