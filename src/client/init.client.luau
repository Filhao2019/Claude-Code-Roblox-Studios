--!strict
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local load = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Loader"))

load(script:WaitForChild("Controllers"))
