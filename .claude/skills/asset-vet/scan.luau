-- Read-only backdoor scan. Set ROOT, then run in the Edit datamodel.
local ROOT: Instance = game:GetService("Workspace")

local PATTERNS = {
	{ "require%s*%(%s*%d", "require by asset id" },
	{ "require%s*%(%s*tonumber", "hidden require" },
	{ "getfenv", "environment tampering" },
	{ "setfenv", "environment tampering" },
	{ "loadstring", "runs text as code" },
	{ "HttpService", "contacts the web" },
	{ "MarketplaceService", "can prompt purchases" },
	{ "TeleportService", "can move players" },
	{ "InsertService", "loads more assets" },
	{ "\\%d%d%d\\%d%d%d", "escaped, obfuscated text" },
}

local scripts, flagged = 0, 0
for _, item in ROOT:GetDescendants() do
	if item:IsA("LuaSourceContainer") then
		scripts += 1
		local ok, source = pcall(function()
			return (item :: any).Source
		end)
		if not ok then
			print(`UNREADABLE {item:GetFullName()}`)
			continue
		end
		local reasons = {}
		for _, pattern in PATTERNS do
			if string.find(source, pattern[1]) then
				table.insert(reasons, pattern[2])
			end
		end
		for line in string.gmatch(source, "[^\n]+") do
			if #line > 500 then
				table.insert(reasons, "very long line")
				break
			end
		end
		if #reasons > 0 then
			flagged += 1
		end
		print(`{item.ClassName} {item:GetFullName()} -> {table.concat(reasons, ", ")}`)
	end
end
print(`{scripts} scripts found, {flagged} flagged`)
