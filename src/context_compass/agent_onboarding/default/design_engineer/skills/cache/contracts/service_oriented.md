# Service-oriented design: docs version

Purpose
- Keep the list of services, owners and consumers true, so that anyone can see whom a change will hit.

Use it when
- A design entry says that a part offers a service to others, or uses one.
- A change to such a part adds or changes an operation, an outcome, an event or a consumer.

What to write down, and what shows that the code has left it

Write down for each service, in the context docs. In a patch, write it as it will be after the change:
- The one part that answers for it, and the facts that only this service may write.
- Each operation with its effect. Say what the answer means: "Booked means that the place in the van is taken." "Accepted" isn't "done".
- Every outcome, including "refused" with its reasons, and "unknown". What a repeat gets back. What isn't promised.
- Its version, and every consumer with what it relies on. A subscriber to its events is a consumer too.
- For an outside provider: the terms that the code relies on, and the date when someone read them.
- For a process across services: who owns the outcome, and what happens when it stops halfway.

The code has left it when:
- A part writes another service's tables or imports its private code. Check jobs and imports too.
- Two places decide the same rule, or a consumer checks first and changes later.
- A consumer, an outcome or an operation isn't on the list.
- A consumer takes everything but a refusal for a success.
- A retry makes a new key each time, or a timeout is saved as "failed".
- No part answers for an operation, or a listed one has no consumer left.

A check on imports and table names finds some of this. It doesn't find a job in another language, or a meaning that drifted. Read those against the description.
