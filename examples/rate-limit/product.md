# Product spec: rate limit per API key

## Problem
One client that sends many requests slows the API for every other client (N-004). Today nothing stops it.

## Users
- API clients, who send requests with an API key.
- The on-call engineer, who needs a clear signal that a client was limited.

## Goals
- A single key cannot take more than its share of requests.
- A limited client knows when to retry.

## Non-goals
- Limits per user, per IP or per endpoint.
- A screen to edit limits. Overrides are set in configuration.

## Requirements

### R-001 Over-limit requests are rejected
When a key has used its limit in the current window, the next request with that key gets HTTP 429 and a `Retry-After` header with the wait in whole seconds (N-003).

### R-002 Keys do not affect each other
Requests made with one key never change how many requests another key has left (N-004).

### R-003 Default and override limit
A key with no override may send 100 requests in any rolling 60 seconds. A key with a configured override uses that value instead.

## Assumptions
- The window is rolling, not a fixed clock minute. A rolling window avoids a burst at each minute boundary.
- Requests rejected with 429 do not count towards the limit.

## Decisions log
- Per key or per user: the user said "Per key. One customer can have three keys and each gets its own limit." (N-004)
- Default size: the user said "100 per minute is fine to start."

## Open questions
None
