# Design spec: rate limit per API key

## Approach
Add one middleware after authentication (N-001). It counts requests per `api_key_id` in a Redis sorted set (N-002) and rejects with 429 when the count in the last 60 seconds has reached the limit.

## Decisions

### D-001 Sliding window log in Redis
Chosen: One sorted set per key, `ratelimit:<api_key_id>`. Members are request ids, scores are timestamps in milliseconds.
Rejected: Fixed window counter, because it allows twice the limit around a minute boundary. In-process counter, because workers do not share memory (N-002).
Evidence: N-002; user said "100 per minute is fine to start."
Revisit when: A single key sends more than 1,000 requests per minute and memory use of the sets matters.

### D-002 Fail open when Redis is down
Chosen: If Redis raises an error, the request is allowed and an error is logged with the key id.
Rejected: Fail closed (return 503), because a cache outage would take the whole API down.
Evidence: N-002; the limiter protects fairness, not security.
Revisit when: The limit is used to protect a paid quota.

### D-003 Run after authentication
Chosen: The middleware is registered directly after the auth middleware and skips requests with no `api_key_id`.
Rejected: Run before authentication using the raw header, because the raw key must not be stored in Redis (N-001).
Evidence: N-001
Revisit when: Unauthenticated endpoints need limits.

## Interfaces

```python
def rate_limit_for(api_key_id: str) -> int:
    """Return the allowed requests per 60 seconds: the override if set, else 100."""


class RateLimitMiddleware:
    async def __call__(self, request: Request, call_next: Next) -> Response: ...
```

Configuration key: `RATE_LIMIT_OVERRIDES`, a map from `api_key_id` to an integer. Response on limit: status 429, header `Retry-After: <seconds>`, JSON body `{"error": "rate_limited"}`.

## Edge cases
- Request exactly at the limit: the 100th request in a window is allowed, the 101st is rejected.
- `Retry-After` is the whole seconds until the oldest counted request leaves the window, rounded up, at least 1.
- Rejected requests are not added to the set, so a client that keeps retrying is let in as soon as the window frees up.
- A key with an override of 0 rejects every request.

## Checks

### C-001 Request over the limit gets 429
Covers: R-001
Kind: test
Setup: A key with an override of 3. Redis is empty.
Action: Send 4 requests with that key within one second.
Expected: Requests 1 to 3 return 200. Request 4 returns 429 with a `Retry-After` header that is an integer between 1 and 60.

### C-002 Window frees up
Covers: R-001
Kind: test
Setup: The same key with an override of 3, and 3 requests already sent. The clock is moved forward 61 seconds.
Action: Send one request.
Expected: The response is 200.

### C-003 Other keys are not affected
Covers: R-002
Kind: property
Setup: Two keys, A and B, with an override of 3 each. Generate random interleaved sequences of requests.
Action: Replay each sequence, then replay only the requests of key A on a fresh Redis.
Expected: Key A gets the same status codes in both runs.

### C-004 Default and override limit
Covers: R-003
Kind: test
Setup: Key A with no override, key B with an override of 5.
Action: Send 101 requests with key A and 6 with key B, each within one second.
Expected: Key A gets 200 for requests 1 to 100 and 429 for request 101. Key B gets 200 for requests 1 to 5 and 429 for request 6.

### C-005 A person can read the 429 body
Covers: R-001
Kind: manual
Setup: A running dev server and one key with an override of 1.
Action: A reviewer sends 2 requests with curl and reads the second response.
Expected: The body is `{"error": "rate_limited"}` and the reviewer can tell from the headers how long to wait.

## Build order
1. `rate_limit_for` and the configuration key, with its test (C-004).
2. The Redis window logic, with C-001, C-002 and C-003.
3. The middleware and its registration after auth, with the 429 response.
4. Run C-005 by hand.

## Open questions
None
