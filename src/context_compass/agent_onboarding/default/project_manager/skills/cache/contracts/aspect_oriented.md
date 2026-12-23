# Aspect-oriented design: planning version

Purpose
- Plan a policy that touches many parts as one piece of work, with proof on every route.

Use it when
- A piece adds or changes timing, logging, tracing or a check that several parts share.

What it changes in cutting, ordering and starting the work
- One piece owns the policy. Spread over the tickets of the parts, it easily gets built twice.
- Not ready: the ticket doesn't say what counts as one, what ends it, or which routes are in and out.
- A new route is new work for the policy.
- Done means a trace from the installed program for each route, with a refusal and a retry.
- Counting something else is a design change. The architect and the owner decide on it first.
