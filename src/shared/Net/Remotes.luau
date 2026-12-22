--!strict
-- The single list of remotes. Document each in docs/architecture/remotes.md.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local NAMES = table.freeze({ "Ping" })
local FOLDER = "Remotes"

local Remotes = {}

local function folder(): Instance
	if not RunService:IsServer() then
		return ReplicatedStorage:WaitForChild(FOLDER)
	end
	local existing = ReplicatedStorage:FindFirstChild(FOLDER)
	if existing then
		return existing
	end
	local created = Instance.new("Folder")
	created.Name = FOLDER
	for _, name in NAMES do
		local remote = Instance.new("RemoteEvent")
		remote.Name = name
		remote.Parent = created
	end
	created.Parent = ReplicatedStorage
	return created
end

function Remotes.get(name: string): RemoteEvent
	assert(table.find(NAMES, name), `unknown remote {name}`)
	return folder():WaitForChild(name) :: RemoteEvent
end

return table.freeze(Remotes)
