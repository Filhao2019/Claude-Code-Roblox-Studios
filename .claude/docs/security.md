# Security

The client is the attacker's machine. It can read ReplicatedStorage, fire any remote with any
arguments at any rate, and move anything it has network ownership of.

For every remote, the server checks in this order:
1. **Rate:** per-player token bucket (`src/shared/Net/RateLimiter.luau`).
2. **Type and shape:** count and types of arguments; reject NaN and infinity (`src/shared/Net/Validate.luau`);
   bound string and table sizes.
3. **Permission and context:** is it this player's thing, are they close enough, is it the right phase,
   can they afford it, is the cooldown over.
4. **Effect:** computed from server state. The client never sends prices, damage or rewards.

Also: no `RemoteFunction:InvokeClient`; no `require(assetId)` or `loadstring`; no API keys, cookies or
webhook URLs in the repo; vet every inserted model (`/asset-vet`); hook checks are a safety net,
not a security boundary.

Reference: https://create.roblox.com/docs/scripting/security/client-server-boundary
