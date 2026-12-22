# Monetization and policy

## Developer products

```lua
local Players = game:GetService("Players")
local MarketplaceService = game:GetService("MarketplaceService")

MarketplaceService:BindReceiptHandler(Enum.ReceiptType.DeveloperProduct, function(info)
	local player = Players:GetPlayerByUserId(info.PlayerId)
	if not player then
		return Enum.ReceiptDecision.NotProcessedYet
	end
	-- grantOnce: in one atomic save, skip if info.PurchaseId is recorded, else grant and record it
	if grantOnce(player, info.ProductId, info.PurchaseId) then
		return Enum.ReceiptDecision.Processed
	end
	return Enum.ReceiptDecision.NotProcessedYet
end)
```

Binding twice for the same receipt type and product errors. A game still using `ProcessReceipt` can
migrate one product at a time.

## Policy checklist
- Paid random items: odds shown, PolicyService gate, a fair path for restricted players.
- Player-written text shown to others goes through `TextService` filtering.
- Maturity and content questionnaire matches what is in the game, and is updated when content changes.
- No third-party IP, no off-platform payment links, no asking for personal information.

See `docs/engine-reference/roblox-platform-facts.md` and re-check before release.
