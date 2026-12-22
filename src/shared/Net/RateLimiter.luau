--!strict
-- Token bucket per key. The clock is passed in so it can be tested.
export type Limiter = {
	allow: (key: unknown) -> boolean,
	forget: (key: unknown) -> (),
}

type Bucket = { tokens: number, last: number }

local RateLimiter = {}

function RateLimiter.new(burst: number, perSecond: number, clock: () -> number): Limiter
	local buckets: { [unknown]: Bucket } = {}
	return {
		allow = function(key: unknown): boolean
			local now = clock()
			local bucket = buckets[key] or { tokens = burst, last = now }
			buckets[key] = bucket
			bucket.tokens = math.min(burst, bucket.tokens + (now - bucket.last) * perSecond)
			bucket.last = now
			if bucket.tokens < 1 then
				return false
			end
			bucket.tokens -= 1
			return true
		end,
		forget = function(key: unknown)
			buckets[key] = nil
		end,
	}
end

return table.freeze(RateLimiter)
