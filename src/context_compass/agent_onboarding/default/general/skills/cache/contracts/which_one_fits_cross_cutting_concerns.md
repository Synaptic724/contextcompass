# Which one fits: Where should a cross-cutting concern run?

Purpose
- Choose where a policy that touches many parts should run, so that it covers every route it promises to cover and counts nothing twice.

Use it when
- One policy, such as timing, logging, tracing or an access check, has to change in several parts that have nothing else in common.
- Callers share a helper, but each one still decides where it starts, what ends it and what counts as a failure.
- Somebody proposes a decorator, middleware, an interceptor or an aspect.
- Two routes do the same work and report different counts.

The options
- Explicit calls: the code calls the policy where it applies, at best in one shared entry that every caller uses. This is the plain way.
- Decorator: a wrapper on chosen functions. Every call through the wrapped function runs the policy.
- Middleware: a layer in the request chain of a host, such as a web framework. It runs for each request that crosses that host.
- Woven aspect: a rule selects places in the program, and a tool builds the policy into them. It can reach calls inside a part, and compiled code from somebody else.

Ask first
- Settle the event first, and the mechanism second.
- "Admitted" means that a request has passed the checks on who may do this and whether the input is valid.

1. What counts as one, and what ends it?
   - Each request that comes in, up to its reply, refusals included: middleware, if its layer encloses the replies that refuse.
   - Each admitted operation, up to the end of its last retry: a place outside the retry, at the entry of the operation.
   - Each attempt as well: two separate series. One observer sits outside the retry, and one sits inside.
   - Work that finishes after the reply: the part that records the finish. A wrapper around the call sees only the start.
2. Which routes reach it? Count scheduled jobs, imports, internal calls and admin tools.
   - One entry, or others that can be required to use it: explicit calls in that entry.
   - A few functions that you can edit, with no shared entry at the right moment: a decorator on each one.
   - Requests that all cross one host, which sees both the start and the outcome: middleware.
   - Code that you can't edit or redirect, that supports weaving and has a stable marker: a woven aspect can be worth its cost. Ask who will check the marker and the installed program at every release.
3. What happens to the action when the policy fails?
   - It goes on, because the record is only useful: any of the four, as long as the caller still gets the original result or error.
   - It has to stop, because the check or the record is required: explicit calls in the part that owns the protected thing.
4. What may the policy see?
   - A reference and an outcome: several options may tie. Take the one whose coverage is easiest to show.
   - More than it should, or a route runs in a process that nobody can inspect: narrow the policy, and move it to a boundary that you can check.
5. What changes often?
   - The signatures of the entries, the deployment settings or the meaning of the results: stay away from a broad selection rule.
   - The policy itself, for many independent parts that mean the same thing by it: one shared rule pays off. Parts that mean different things need different rules.
   - Little, and the team is small: price each option by what it adds to every review, release and search for a fault. Where a shared entry exists, the plain way costs the least.

Why the first question decides
- A parcel service times "change the delivery day". The first try fails after 10 ms, the retry waits 5 ms, and the second try works in 20 ms.
- A timer outside the retry reports one change of 35 ms. A timer inside reports two tries, of 10 ms and 20 ms, and the wait is gone.
- When the first try works, both report the same thing. So a test of the good case can't tell them apart.

Where each one works best
- Explicit calls: one operation owns the whole interval, and nobody can reach the effect another way. Also for every required check or record. Not when each caller has to rebuild the same start, stop and failure rules, because a shared helper doesn't stop those from drifting apart. Not when parts do real work before they reach the shared entry.
- Decorator: a few known functions that you can edit, each starting at the same kind of event. Not when the application may have registered the bare function. Not when the function returns a handle before the work is done. Not while the order of the stack is untested.
- Middleware: a rule about requests and replies on one host. Not for jobs, workers or direct calls. Not when the result comes after the reply. Not when an error arrives as a normal reply and would be counted as a success.
- Woven aspect: independent parts with stable markers, or an internal call or a supplier's code that no wrapper can reach, and a team that can check the matches in every runtime. Not for a small team without the tools. Not for entries that change often. Not for a required rule whose coverage nobody can show.

How each one fails without anybody noticing, and the check that shows it
- Explicit calls: a worker reaches the effect without the shared entry. A test of the entry still passes. Follow each route from its start.
- Decorator: a route holds the bare function, or a wrapper inside the retry reports two events for one request. Look at what the application registered, and run a retry that recovers.
- Middleware: a refused request counts as admitted, an error counts as a success, or a job finishes outside the host. Send one of each.
- Woven aspect: one process loads a copy without weaving, and the work succeeds with no record. Run an admitted internal call, a refused request and a preview in every runtime. Only the first may count.

What each one costs

| | Explicit calls | Decorator | Middleware | Woven aspect |
| --- | --- | --- | --- | --- |
| Reading the code | The order is visible on the spot | A mark on each function. The effect and the order are in the wrappers | The order is in the settings of the host | You need the code, the selection rule, the order and the installed setup |
| Changing the policy | One edit in a shared entry. Several when every caller places it | One edit in the wrapper. Each new function needs the mark | One edit in the host. Work outside the host needs its own place | One edit for many unrelated parts. A changed signature can silently drop one |
| Proving it | Drive each real caller. A test of the helper alone says nothing about a way around it | Test the function that the application really registered, and a route without the mark | Drive the assembled host, with early replies and errors. Check workers separately | Compare expected and real matches in each runtime. Then run normal, failing and internal paths |
| Speed | Easy to see. The recorder can cost more than the call | Added work at each call. A slow export or callback holds up the caller | Paid by everything that crosses, unrelated routes too | Checks at run time and captured context in many places. Count the real matches |
| Several processes | Each one uses the same entry | Each one needs the same wrapped function | Each host needs the same chain | Each runtime needs the weaving. One process covers nothing in another |
| Protection | A required check sits with its owner | Works only when every access passes through it | Can refuse early. A cache or a route outside it needs its own check | Can catch too much and leak data. Missing weaving leaves the check out |
| Load on the team | Little machinery. Scattered calls cost you when they have to change together | Small. A growing stack needs an owner | Small where the host exists. It ties the policy to that host | Tools, skills and proof at each release |
| First delivery | Fast when the entry exists. Slower when you have to make one | Fast with a few stable functions. Check `async` functions | Fast for a rule about the whole host | Fast only when the tools and a stable selection rule are already there |

What combines, and what clashes
- Combines: different questions in different places. Middleware counts the requests that come in, the entry counts admitted operations, and an observer inside the retry counts attempts.
- Combines: aspect-oriented design with plain code. The design decides every placement, and explicit calls carry them out.
- Clashes: two mechanisms that produce the same event. It gets counted twice. Give each event one producer. While you switch, let the second one write to a separate series.
- Clashes: a recorder whose error looks like a failure that may be retried. The retry then repeats work that was already saved.
- Clashes: a policy that is easy to change in one place, and local code that is easy to follow. You get more of one and less of the other.
- Every option needs the same three things: a stable meaning of "admitted", an identity for the request and a final outcome. For a saved change, the outcome comes from the part that owns the write, never from a status code.

What would change the answer
- A new route starts its work before the shared entry, and a trace shows the missing piece: move to a decorator where you control the function, or to weaving where you don't.
- All routes have come together in one entry, with the same start, end and failure rule: go back to explicit calls. Remove the other producers after you have tried each route.
- The first route appears that doesn't cross the host, or the result starts to come after the reply: move from middleware to the entry or the job. Keep the middleware for the count of requests, if somebody still uses that.
- A changed signature or loader drops a match, or a preview or the recorder itself gets matched: narrow the selection, or replace it.
- The owner wants to count saved decisions instead of tries: move the evidence to the part that saves them.
- The recorder slows the replies down: change how records are sent. The place can stay.

Then open
- Explicit calls in one shared entry: `cache/objects/facade.md` (developer) or `cache/objects/structural.md` (architect).
- A decorator, middleware or a woven aspect: `cache/contracts/aspect_oriented.md`. Open it for explicit calls too, once the policy needs a design of its own.
- `cache/objects/which_one_fits_adding_behavior_around_an_object.md`: when the wrapper is an object with the same interface as the thing it wraps.
- `subjects/security.md`: when the policy is a required check or audit.
- `cache/failure/transactional_outbox.md` (developer): when a record has to be saved together with the change.
