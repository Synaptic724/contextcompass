# failure: what happens when something is slow, silent or down

For the architect. Open one of these, not all of them. While you work out a design, open each one that was chosen.

## How it's done

- `integration.md` (10,313 tokens): Integration patterns: design version
  - Decide where messages earn their cost, and say honestly which promises change when two parts talk through them.
  - Open it when: Two parts or two systems have to exchange work or news, and one of them changes, fails or is released on its own; or a part has to keep working while the one that it sends to is down; or a call goes out, and the answer comes back later, as a callback, a text or a file. These patterns apply then, even if nobody installs a message broker; or an owner or a plan names a queue, an event, a webhook, a broker, an outbox or a service bus; or a plan that you check sends, receives, routes, translates or retries messages.
- `resilience.md` (9,535 tokens): Resilience patterns: design version
  - Decide which failures the design has to answer, pick the smallest pattern for each, and see when a pattern changes what people were promised.
  - Open it when: A part depends on something that can be slow, gone, or silent about what it did; or two systems have to agree, but can't save their changes in one transaction; or slow or less important work takes what the important work needs; or the owner says "it must never get lost", "never twice", or "it has to stay up"; or a plan adds a timeout, a retry, a queue, an outbox, a breaker or a saga that the design doesn't name.

## What only the developer has

`bulkheads`, `choreographed_sagas`, `circuit_breakers`, `commands_documents_events`, `dead_letters`, `endpoints`, `idempotency_keys`, `load_shedding`, `mail_that_arrives`, `messages_and_channels`, `orchestrated_sagas`, `publish_and_subscribe`, `rate_limiting`, `request_and_reply`, `retries`, `routing`, `timeouts`, `transactional_outbox`, `transformation`, `watching_and_changing`.

The developer chooses among these. When a promise depends on one, name it in the design entry, with the promise it keeps. The developer then opens the skill for it.
