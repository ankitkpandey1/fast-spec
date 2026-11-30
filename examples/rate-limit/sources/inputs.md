# Inputs: rate-limit

### U-001 The idea
In reply to: start
> Each API key should be limited so one noisy client cannot slow down the others.

### U-002 Per key or per customer
In reply to: Should the limit apply to each API key or to each customer?
> Per key. One customer can have three keys and each gets its own limit.

### U-003 The default limit
In reply to: What should the default limit be?
> 100 per minute is fine to start.

### U-004 Approval
In reply to: the summary of product.md and design.md
> Looks right, go ahead.
