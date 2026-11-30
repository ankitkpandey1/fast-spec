# Question format

Read this before the first question. Use it in both interviews.

Every question has five parts, in this order.

1. **Problem.** The context, so the user does not have to remember anything. Say what we know and
   cite the note ids it rests on. Two to five sentences.
2. **Question.** One issue. One sentence ending in a question mark.
3. **How to decide.** The one or two facts about the user's situation that should drive the
   choice. Phrase them so the user can check them in seconds.
4. **Options.** Two to four. Each says what it is and what follows from it. Plain technical
   English.
5. **Recommendation.** Always give one: one option and the reason. Say what it rests on: the
   note ids, or "my judgment, no note supports it" when there is no evidence.

Rules:
- Short sentences. Gloss any term the user did not use first.
- No internal ids except note ids.
- With no question tool, put the questions of one round in one message, numbered, each in the
  full shape, and stop until the user answers. The split of a question between message and
  tool applies only when a tool is used.
- One question closes exactly one hole. Never ask what a note answers: close that hole with the
  note instead.
- Record the answer in the user's words in the Decisions log (product) or in the Evidence line of
  the decision (design).

## Good example 1 (product)

**Problem.** Today any client can send as many requests as it likes. One client that sends a lot
slows down the others (N-004). The auth middleware knows the API key of each request (N-001), but
a customer can own several keys (N-004).

**Question.** Should the limit apply to each API key or to each customer?

**How to decide.** Do customers share one budget across their keys, or does each key stand for
a separate app?

**Options.**
1. Per key. Each key has its own count. A customer with three keys can send three times as much.
2. Per customer. All keys of a customer share one count. We must look up the owner on every
   request.

**Recommendation.** Option 1. The notes show the key is known on every request and the owner is
not (N-001).

## Good example 2 (design)

**Problem.** The limiter keeps its counts in Redis (N-002). If Redis is down, the limiter cannot
count. The API has no other reason to need Redis on the request path (N-002).

**Question.** What should a request do when the count cannot be read?

**How to decide.** Is the limit there for fairness, or to protect something that costs money?

**Options.**
1. Allow the request and log an error. A Redis outage does not take the API down. A noisy client
   is not limited during the outage.
2. Reject with 503. The limit always holds. A Redis outage takes the whole API down.

**Recommendation.** Option 1, because the user said the goal is fairness between clients (N-004).

## Bad example 1: no context, no decision help

"Do you want per-key or per-user limits?"

This gives no problem, no consequences and no way to decide. The user must work out what each
choice costs. It has no recommendation.

## Bad example 2: several issues and a question the notes answer

"What limit should we use, should we use Redis, and which HTTP status do we return? Also, does
the app already use Redis?"

This mixes four issues in one question. The last one is answered by reading the code (N-002), so
it must not be asked. Split the rest into separate questions, each in the full shape.
