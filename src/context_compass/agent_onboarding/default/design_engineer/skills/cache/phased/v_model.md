# V-model: docs version

Purpose
- Keep the path from each need to its results complete, so that someone who didn't watch the work can follow it.

Use it when
- The config or the ticket names the V-model.

What to write down, and what shows that the code has left it
- For each promise: the need it serves, the part that keeps it, its checks with their level, and each result with its version.
- **The links run both ways.** Read forward from a need to its results. Read back from a failure to the promise and the need it threatens.
- Start from the agreed promises, not from the tests. The tests hide what nobody tested.
- Report a promise without a check, a check without a result on this version, a check for a promise that's gone, and a join that only ran with a stand-in.
- Keep planned, not run, failed, inconclusive and accepted exception apart. None of them is a pass.
- Keep real use in a list of its own. Passed checks don't show that the need is met.
- Compare each link with the test itself. A wrong link is worse than a missing one, because it looks like proof.
- Keep old results with their versions. A change adds new ones.
