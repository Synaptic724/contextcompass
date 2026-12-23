# Aspect-oriented design: docs version

Purpose
- Make visible what runs around a part, because the code of that part doesn't show it.

Use it when
- A design entry names a policy that runs around several parts, such as timing, logging or a check.
- A change touches a wrapper, the order of middleware, a selection rule, or the signature or registration of a covered function.

What to write down, and what shows that the code has left it
- The event: what counts as one, what starts it, what ends it, and the names of the results. Left when a retry adds a second record to a count of requests, or when a refusal counts as an error.
- What is covered, and what stays out on purpose. Left when a new entry, overload or helper is on neither list.
- The order of the layers, from the outside in. Left when the timer and the retry have changed places. Tests of a first success don't notice.
- What is really installed on each route: which function, class or chain. Left when a route holds the bare function, or a copy without weaving.
- The one producer of each event. Left when an old and a new one both run.
- What the policy may see. Left when it picks up whole arguments or results.
- What happens when it fails: the work goes on, or it stops. Left when an error of the recorder reaches the caller, or when a required record can be skipped.
- For every covered part: which policies run around it. Write it in `src_components` too, not only in the design entry.
- Keep four things apart: a request that comes in, an admitted request, an attempt and a delivery. Give each series one of them.
- Say what a finding rests on. The code shows what was meant. A report of the matches or the registration shows what was installed. A trace shows what ran.
- When a series changes its meaning, keep the old definition and the date. Write a gap as a gap, never as zero.
