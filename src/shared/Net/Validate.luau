--!strict
-- Pure checks for values that arrive from a client.
local Validate = {}

function Validate.finiteNumber(value: unknown): boolean
	return type(value) == "number" and value == value and value ~= math.huge and value ~= -math.huge
end

function Validate.integerInRange(value: unknown, min: number, max: number): boolean
	if not Validate.finiteNumber(value) then
		return false
	end
	local number = value :: number
	return number % 1 == 0 and number >= min and number <= max
end

function Validate.shortString(value: unknown, maxBytes: number): boolean
	return type(value) == "string" and #value <= maxBytes and utf8.len(value) ~= nil
end

return table.freeze(Validate)
