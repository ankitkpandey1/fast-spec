# Notes: rate limit per API key

Idea (user's words): "Each API key should be limited so one noisy client cannot slow down the others."

Web research: yes

### N-001 Every request is tied to an API key before any handler runs
Source: src/api/middleware/auth.py:41
Kind: code
The auth middleware sets `request.state.api_key_id`. No other code reads the raw key. A limiter placed after this middleware can use `api_key_id` as its identity.

### N-002 Redis is already a dependency and is shared by all API workers
Source: src/api/cache.py:12
Kind: code
`get_redis()` returns one pooled client. Workers run as separate processes, so an in-process counter would not be shared.

### N-003 The standard way to tell a client it is limited is 429 with Retry-After
Source: https://www.rfc-editor.org/rfc/rfc6585#section-4
Kind: web
RFC 6585 defines 429 Too Many Requests and says the response may include a Retry-After header.

### N-004 Limit is per key, not per user
Source: user, first answer in the product interview
Kind: user
"Per key. One customer can have three keys and each gets its own limit."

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
