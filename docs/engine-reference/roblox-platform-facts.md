# Roblox platform facts

Checked **2026-12-22**. Roblox changes weekly and model training lags behind it.
Verify with the linked page (or Studio MCP `http_get`) before relying on a detail,
and update the date when you do.

| Topic | Fact | Source |
|---|---|---|
| Studio MCP | Built into Studio. Enable under Assistant > ... > Manage MCP Servers. stdio only. `save_place` never publishes. | https://create.roblox.com/docs/studio/mcp |
| Script Sync | Built-in two-way sync of scripts and folders. Other instances in a synced folder are ignored. | https://create.roblox.com/docs/scripting/sync |
| Rojo | Partially managed (code in Git, world in the place) suits most teams. `rojo syncback` needs 7.7+. | https://create.roblox.com/docs/projects/file-based-workflows |
| Receipts | `MarketplaceService:BindReceiptHandler` is the newer alternative to the legacy `ProcessReceipt` callback. | https://create.roblox.com/docs/reference/engine/classes/MarketplaceService |
| Input | Input Action System is fully released (June 2026). | https://devforum.roblox.com/t/4678416 |
| Server Authority | Released. `Workspace.AuthorityMode = Server` also requires NextGenerationReplication, PlayerScriptsUseInputActionSystem, Deferred SignalBehavior, UseFixedSimulation and StreamingEnabled. | https://create.roblox.com/docs/projects/server-authority |
| Luau types | The new type solver is generally available. | https://devforum.roblox.com/t/4084991 |
| Data store budgets | Experience-wide per minute: read 300 + 40 x CCU, write 300 + 20 x CCU. Per server default: 60 + 40 x players. | https://create.roblox.com/docs/cloud-services/data-stores/error-codes-and-limits |
| Data store size | Value 4,194,304 characters; key, name and scope 50. Storage 500 MB + 1 MB per lifetime user. | same page |
| Paid random items | Show numeric odds before purchase; gate with `PolicyService:GetPolicyInfoForPlayerAsync().ArePaidRandomItemsRestricted`. | https://create.roblox.com/docs/production/monetization/paid-random-items |
| Brazil | Users under 18 cannot access paid random items. | https://en.help.roblox.com/hc/cs/articles/48706630819476 |
| Publishing | Reaching Roblox Kids and Select accounts has extra requirements (rating, age check and more). | https://create.roblox.com/docs/production/publishing/kids-and-select |
| Cloud tests | Open Cloud Luau Execution runs a script on a real server: 5 minute limit, 10 concurrent tasks per place. | https://create.roblox.com/docs/cloud/reference/features/luau-execution |
