--!strict
-- Example of a safe remote: rate limit, validate, then act on server state. Delete when you have your own.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local Config = require(Shared:WaitForChild("Config"))
local RateLimiter = require(Shared:WaitForChild("Net"):WaitForChild("RateLimiter"))
local Remotes = require(Shared:WaitForChild("Net"):WaitForChild("Remotes"))
local Validate = require(Shared:WaitForChild("Net"):WaitForChild("Validate"))

local PingService = {}

local limiter = RateLimiter.new(1, 1 / Config.PingCooldownSeconds, os.clock)
local remote: RemoteEvent

function PingService.init()
	remote = Remotes.get("Ping")
end

function PingService.start()
	remote.OnServerEvent:Connect(function(player: Player, sequence: unknown)
		if not limiter.allow(player) or not Validate.integerInRange(sequence, 1, 1000000) then
			return
		end
		remote:FireClient(player, sequence)
	end)
	Players.PlayerRemoving:Connect(limiter.forget)
end

return PingService
