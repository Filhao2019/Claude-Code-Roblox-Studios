--!strict
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Remotes =
	require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Net"):WaitForChild("Remotes"))

local PingController = {}

function PingController.start()
	local remote = Remotes.get("Ping")
	remote.OnClientEvent:Connect(function(sequence: number)
		print(`server answered ping {sequence}`)
	end)
	remote:FireServer(1)
end

return PingController
