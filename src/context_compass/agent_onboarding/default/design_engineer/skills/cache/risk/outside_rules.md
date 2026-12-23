# Rules from outside: docs version

Purpose
- Keep the trail from each outside rule to its proof, so that a stranger can follow it without asking.

Use it when
- The HLD or a design entry names a law, a contract or a standard.
- An auditor or a customer wants to see where a rule is met.
- A release touches a part that keeps such a rule, or the rule changes.

What to write down, and what shows that the code has left it
- **One table in `tests_architecture.md`, with a row for each requirement:** its name from the HLD, the part, the check, and the last result with its version and its release ticket.
- **Start from the rules, never from the tests.** A list made from the tests hides every rule that nobody thought of testing.
- **One word for each result:** planned, not run, passed, failed, inconclusive (something was missing), superseded (the rule was replaced), or exception (who allowed it, and until when). It's "passed" only if every check in the row has passed.
- **A link isn't a result, and a result counts only for its version.** Older results stay on their release tickets.
- **The code has left it** when a rule has no check, a check serves a rule that's gone, the last result is older than what's live, a new way in goes around the part, or a setting that the rule rests on has changed without the owner's yes.
- Before such a release, read the table from the rules to the results, and tell the project manager about every hole.
- You don't say what a rule means. Ask the architect.
- In a public repository, a gap that somebody could use never stands in the table or on a ticket. Tell the owner and the project manager directly.
