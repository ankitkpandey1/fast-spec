# Design spec: rate limit per API key

## Approach
Add one middleware after authentication (N-001). It counts requests per `api_key_id` in a Redis sorted set (N-002) and rejects with 429 when the count in the last 60 seconds has reached the limit.

## Decisions

### D-001 Sliding window log in Redis
Chosen: One sorted set per key, `ratelimit:<api_key_id>`. Members are request ids, scores are `time.time()` in milliseconds.
Rejected: Fixed window counter, because it allows twice the limit around a minute boundary. In-process counter, because workers do not share memory (N-002).
Evidence: N-002; user said "100 per minute is fine to start."
Precedent: none, searched src/api for a sorted set or any request counter and found none (H-002).
Revisit when: A single key sends more than 1,000 requests per minute and memory use of the sets matters.

### D-002 Fail open when Redis is down
Chosen: If Redis raises an error, the request is allowed and an error is logged with the key id.
Rejected: Fail closed (return 503), because a cache outage would take the whole API down.
Evidence: N-002; the limiter protects fairness, not security.
Precedent: none, searched src/api for code that catches a Redis error and found none.
Revisit when: The limit is used to protect a paid quota.

### D-003 Run after authentication
Chosen: The middleware is registered directly after the auth middleware and skips requests with no `api_key_id`.
Rejected: Run before authentication using the raw header, because the raw key must not be stored in Redis (N-001).
Evidence: N-001
Precedent: src/api/middleware/auth.py:41, the auth middleware, which reads the request the same way (N-001).
Precedent quote: `request.state.api_key_id = key.id`
Revisit when: Unauthenticated endpoints need limits.

## Interfaces

```python
def rate_limit_for(api_key_id: str) -> int:
    """Return the allowed requests per 60 seconds: the override if set, else 100."""


class RateLimitMiddleware:
    async def __call__(self, request: Request, call_next: Next) -> Response: ...
```

Configuration key: `RATE_LIMIT_OVERRIDES`, an environment variable that holds a JSON map from `api_key_id` to an integer. It is read once at start-up with the other settings (N-006). No environment sets it today, and none needs to: when it is not set, every key gets 100. Response on limit: status 429, header `Retry-After: <seconds>`, JSON body `{"error": "rate_limited"}`.

How it runs: `RateLimitMiddleware` has the same shape and imports as the auth middleware, from the web framework the app already uses (N-001). It is added in `src/api/app.py` with `app.add_middleware(RateLimitMiddleware)`, on the line after the auth middleware, so it runs for every request after auth (N-001). It reads `request.state.api_key_id` and gets its client from `get_redis()` (N-002). It calls `rate_limit_for` on every request; the overrides it reads were loaded once at start-up. Each counted request is written to Redis at once with one `ZADD`; there is no transaction to commit. On a Redis error it lets the request through and logs the key id (D-002). `rate_limit_for` never fails: an unknown key gets the default.

## Edge cases
- Request exactly at the limit: the 100th request in a window is allowed, the 101st is rejected.
- `Retry-After` is the whole seconds until the oldest counted request leaves the window, rounded up, at least 1.
- Rejected requests are not added to the set, so a client that keeps retrying is let in as soon as the window frees up.
- A key with an override of 0 rejects every request.

## Checks

Runs in: pytest, against the Redis that the test job starts, with full rights on it (N-005). These fixtures exist today (N-005):
- `redis` empties Redis. It runs before each test, and C-003 also calls it before each of its two runs of every generated example.
- `client` builds the app after the test has set `RATE_LIMIT_OVERRIDES`. `client.as_key(api_key_id)` sends requests as that `api_key_id`. Any string works; no key has to be created first.
- `frozen_clock` patches `time.time()`, the clock D-001 reads. `frozen_clock.set(seconds)` sets an absolute time. Every automated check below starts at time 0 with the clock frozen.
- `hypothesis` is already a test dependency.

C-005 runs on a developer's local server with its own local Redis.

### C-001 Request over the limit gets 429
Covers: R-001
Kind: test
Setup: A key with an override of 3. Redis is empty.
Action: Send 4 requests with that key at time 0. Set the clock to 45 seconds and send a fifth.
Expected: Requests 1 to 3 return 200. Request 4 returns 429 with `Retry-After: 60`. Request 5 returns 429 with `Retry-After: 15`.
Fails if: the limit is off by one, the 429 has no `Retry-After` header, or its value is not the wait until the oldest counted request leaves the window.

### C-002 Window frees up
Covers: R-001
Kind: test
Setup: The same key with an override of 3. At time 0, 3 requests are sent and get 200. At 30 seconds, 3 more are sent and get 429. The clock is then moved to 61 seconds.
Action: Send one request.
Expected: The response is 200.
Fails if: old requests never leave the window, or rejected requests are counted.

### C-003 Other keys are not affected
Covers: R-002
Kind: property
Setup: Two keys, A and B, with an override of 3 each. Generate, with `hypothesis`, interleaved sequences of 0 to 20 requests per key, all within one second, so most sequences go over the limit.
Action: Replay each sequence, then replay only the requests of key A on a fresh Redis.
Expected: Key A gets the same status codes in both runs.
Fails if: the counts of different keys share one Redis key, or a request of one key changes another key's count.

### C-004 Default and override limit
Covers: R-003
Kind: test
Setup: Key A with no override, key B with an override of 5.
Action: Send 101 requests with key A and 6 with key B, each within one second.
Expected: Key A gets 200 for requests 1 to 100 and 429 for request 101. Key B gets 200 for requests 1 to 5 and 429 for request 6.
Fails if: the override is ignored, or the default is not 100.

### C-005 A person can read the 429 body
Covers: R-001
Kind: manual
Setup: A local dev server started with `RATE_LIMIT_OVERRIDES={"dev-key": 1}`. Requests are sent as the `api_key_id` `dev-key`.
Action: A reviewer sends 2 requests with curl within one second and reads the second response.
Expected: Status 429, the body is exactly `{"error": "rate_limited"}`, and `Retry-After` is an integer from 1 to 60.
Fails if: the status is not 429, the body is not exactly that JSON, or `Retry-After` is missing.

## Build order
1. `rate_limit_for` and the configuration key, with its test (C-004).
2. The Redis window logic, with C-001, C-002 and C-003.
3. The middleware and its registration after auth, with the 429 response.
4. Run C-005 by hand.

## Open questions
None
