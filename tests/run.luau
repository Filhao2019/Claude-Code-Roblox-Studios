--!strict
-- Tests for pure modules, run with: lune run tests/run
local process = require("@lune/process")
local RateLimiter = require("../src/shared/Net/RateLimiter")
local Validate = require("../src/shared/Net/Validate")

local failed = 0
local function check(name: string, condition: boolean)
	if not condition then
		failed += 1
	end
	print(`{if condition then "PASS" else "FAIL"} {name}`)
end

check("rejects NaN", not Validate.finiteNumber(0 / 0))
check("rejects infinity", not Validate.finiteNumber(math.huge))
check("rejects numeric strings", not Validate.finiteNumber("5"))
check("accepts an integer in range", Validate.integerInRange(5, 1, 10))
check("rejects a fraction", not Validate.integerInRange(1.5, 1, 10))
check("rejects an oversized string", not Validate.shortString("abcdef", 5))

local now = 0
local limiter = RateLimiter.new(2, 1, function()
	return now
end)
check("allows the burst", limiter.allow("a") and limiter.allow("a"))
check("blocks past the burst", not limiter.allow("a"))
check("limits each key separately", limiter.allow("b"))
now = 1
check("refills over time", limiter.allow("a") and not limiter.allow("a"))

if failed > 0 then
	process.exit(1)
end
