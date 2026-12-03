# Notes: rate limit per API key

Idea (user's words): "Each API key should be limited so one noisy client cannot slow down the others."

Web research: yes

Change: feature

### N-001 Every request is tied to an API key before any handler runs
Source: src/api/middleware/auth.py:41
Kind: code
Quote: `request.state.api_key_id = key.id`
The auth middleware sets `request.state.api_key_id`. No other code reads the raw key. A limiter placed after this middleware can use `api_key_id` as its identity. Middleware is added in `src/api/app.py` with `app.add_middleware(...)`, one line each, in the order it runs.

### N-002 Redis is already a dependency and is shared by all API workers
Source: src/api/cache.py:12
Kind: code
Quote: `def get_redis() -> Redis:`
`get_redis()` returns one pooled client. Workers run as separate processes, so an in-process counter would not be shared.

### N-003 The standard way to tell a client it is limited is 429 with Retry-After
Source: https://www.rfc-editor.org/rfc/rfc6585#section-4
Kind: web
RFC 6585 defines 429 Too Many Requests and says the response may include a Retry-After header.

### N-004 Limit is per key, not per user
Source: user, first answer in the product interview
Kind: user
"Per key. One customer can have three keys and each gets its own limit."

### N-005 Tests run against a real Redis that each test empties first
Source: tests/conftest.py:18
Kind: code
Quote: `redis_client.flushdb()`
The `redis` fixture connects to the Redis that the test job starts, with full rights, and empties it before each test. The `frozen_clock` fixture patches `time.time()`; `frozen_clock.set(seconds)` sets an absolute time. The `client` fixture builds the app after the test has set its environment variables, and `client.as_key(api_key_id)` sends requests as that key. Property tests use the `hypothesis` library.

### N-006 Settings are environment variables read once at start-up
Source: src/api/settings.py:9
Kind: code
Quote: `class Settings(BaseSettings):`
Local runs read `.env`. Staging and production set the same variables in their environment files. A variable that is not set takes its default.

## Holes

### H-001 Whether the limit applies to each key or to each customer
Phase: product
Raised by: recon
Tried: code: src/api/middleware/auth.py knows the key but not the owner (N-001); web: none, this
  is the user's intent, not an outside fact
Closed by: user, "Per key. One customer can have three keys and each gets its own limit."

### H-002 What the default limit is
Phase: product
Raised by: recon
Tried: code: searched src/api for an existing limit or config key, none found; web: none, the
  right number depends on this product's traffic
Closed by: user, "100 per minute is fine to start."

### H-003 What a limited client receives
Phase: design
Raised by: recon
Tried: code: no handler returns 429 today; web: the HTTP standard for too many requests (N-003)
Closed by: note N-003

### H-004 Where the counts are kept
Phase: design
Raised by: recon
Tried: code: src/api/cache.py shows Redis is shared by all workers (N-002); web: none, the code
  answers it
Closed by: note N-002

### H-005 Whether the window is rolling or a fixed clock minute
Phase: product
Raised by: recon
Tried: code: no limiter exists to follow (H-002); web: how fixed and sliding windows behave at
  the minute edge, in the recon search
Closed by: agent, a rolling 60 seconds, which avoids a burst at each minute boundary. If wrong:
  a client that counts by clock minute sees a 429 earlier than it expects; the window logic
  changes in one function.

### H-006 Whether rejected requests count towards the limit
Phase: design
Raised by: recon
Tried: code: no limiter exists to follow (H-002); web: none, this is a choice for this API, not
  an outside fact
Closed by: agent, they do not count, so a client is let in as soon as the window frees up. If
  wrong: a client that retries in a loop gets in sooner than a stricter limiter would allow; one
  line in the limiter changes.
