# Aspect-oriented design: design version

Purpose
- Give a policy that cuts across many parts a design of its own: what counts as one, which routes it covers, in which order it runs and what happens when it fails.

Use it when
- A change to one policy, such as timing, logging, tracing or a check, means edits in several parts that have other jobs.
- Callers share a helper, and each one still decides where it starts, what ends it and what a failure is.
- Two routes do the same work and report different numbers.
- A policy has to reach code that no wrapper and no host can reach.
- The owner or the config names aspect-oriented design, or a tool for it such as AspectJ.

## Don't use it when
- Every caller already goes through one operation that owns the whole interval. An ordinary call there is one edit. This is the plain way, and it is enough.
- The policy is a business rule. "No van carries two loads at once" belongs to the part that has the facts and makes the write. A policy from outside can watch that rule. It can't enforce it.
- The policy is a required check or record, and nobody can show that it runs on every route. Put it in the part that owns the protected thing.
- Only calls to a library repeat. Count the decisions that have to change together, not the calls to a logger.

Keep two questions apart
- Which policy, where and in what order? That is worth designing whenever a policy touches several parts.
- Does a tool weave it in? Weaving means that a rule selects places in the program, and a tool builds the policy into them. Leave it out when the signatures of the entries change often, when nobody can check what each process has loaded, or when a few functions that you can edit are all there is.

## Ask first
Ask the owner, in plain words:

| Ask | What the answer decides |
| --- | --- |
| What should count as one: each request that comes in, each one that we let through, or each try? | The unit. Each unit needs its own place |
| When is it over: at the reply, after the last try, or when the result is saved? | The end. Work that finishes later needs a witness in the part that saves the result |
| Is "no" a failure? | Which results get a name of their own: done, refused, failed, unknown |
| In which ways can this work start? Think of the website, the phone desk, night jobs, imports and admin tools | The routes that have to be covered |
| What must not be counted? | What stays out: previews, helpers, refused requests |
| When the recording breaks, does the work go on? | Useful or required. These are two different designs |
| Who reads the records, and what may they see? | What the policy may pick up |
| Who decides when we want to count something else? | The owner of the definition |

When the method is named or locked, ask what exactly is fixed:
- Only the separation: the policy has one home, and everybody can see where it applies. A plain wrapper or a shared entry may be enough.
- A tool, such as AspectJ: then the work has to show the aspect, what it selects, its order, what was really woven, and tests of the combined program.
- The exact behavior of the tool, such as which places it can select and how code gets loaded: then write those down as requirements.

Say so when the fixed tool puts a required rule where nobody can show that it always runs.

## What it costs
- The design costs one agreement about the event, one list of what is covered, and one real trace for each route. That pays off as soon as anybody relies on the number or the check.
- Weaving costs understanding. To know what one method does, you need its code, the selection rule, the order of the aspects and the installed setup. The method itself shows only the first.
- Weaving needs proof at every release. A changed signature, a copy that was loaded without weaving or a new aspect that runs first can break the promise, and the policy's own code hasn't changed.
- Every process needs its own setup. A rule in one process covers nothing in another.
- What you save is edits: one rule in place of the same change in many independent parts. With one entry or a few functions, there is little to save.
- Count the records before you choose. A series for requests gives one record for each request. A series for attempts adds one for each try. Two mechanisms on one series double the records, and there is no more traffic than before.

`cache/contracts/which_one_fits_cross_cutting_concerns.md` sets the costs of the mechanisms side by side.

## How it shapes the parts

What belongs where
- The policy becomes a part, with its own design entry and one owner.
- Business parts keep their rules, their data and their protected actions.
- Each covered place has a name or a marker with a stated meaning, such as "an admitted change of delivery day starts here". "Admitted" means that the request has passed the checks on who may do this and whether the input is valid.
- The design entry of every covered part names the policies that run around it. Its code doesn't show them.
- Look for a cut that removes the problem. What cuts across depends on how the system is divided. When all callers meet in one operation, the policy doesn't cut across anymore.

The words
- Aspect: one policy, with the rule for its places and the code that runs there.
- Join point: a place in the running program where a policy can attach. The call of a method is one. The execution of its body is another.
- Pointcut: the rule that selects join points.
- Advice: what the policy does at them.
- Precedence: the order, when several pieces of advice meet at one join point.
- Weaving can happen when the program is compiled, afterward on the compiled files, or when they are loaded.

How much power the policy gets

| Advice | It can | Use it for | Where it lets you down |
| --- | --- | --- | --- |
| Before | Look, and stop the call with an error | A check at the entry | It knows nothing about the result |
| After a normal return | See the result, a refusal included | Recording results | It never runs when the process dies after the save and before the return |
| After an error | See the error | Recording failures | It sees nothing when a layer inside has swallowed the error |
| After either one | Run at every exit | Cleaning up | When it fails itself, it hides the original result |
| Around | Run the call zero, one or many times, and replace the result | Timing runs it once. A retry runs it again | It can change what the business does, and the method doesn't show it |

Give the policy no more power than its job needs.

The order of the layers, from the outside in: admission, the timer for the request, the retry, the timer for one attempt, the work.
- A timer outside admission counts the refused requests too.
- A timer between admission and retry measures the whole admitted request, waits included.
- A timer inside the retry measures each attempt, and the waits are gone.
- A retry can read protected data a second time. Each read needs its own check and its own record.

What each mechanism reaches

| Mechanism | It runs for | It misses |
| --- | --- | --- |
| Explicit call in a shared entry | Every caller of that entry | Work before the entry, and routes that go around it |
| Decorator on a function | Calls through the wrapped name | The bare function, when somebody still holds it. Every function without the mark |
| Proxy around an object | Calls that come from outside | Calls that the object makes to itself. Objects that were built without the proxy |
| Middleware in a host | Requests that cross that host | Jobs, direct calls, and everything after the reply |
| Woven aspect | Selected places in woven code, calls inside a part included | Code that was loaded without weaving. A method whose signature no longer fits the rule |

Where the truth is
- An error at the edge doesn't tell you whether a change was saved. The part that owns the write knows.
- A record that may never miss a saved change has to be saved together with it, and delivered afterward (a transactional outbox). That proves that you will publish. It doesn't prove that anybody received it.
- When every read of protected data has to be on record, write the record first. Read only after it is safely stored. The price: while the audit store is down, nobody can read. Tell the owner.
- That record proves that a read was allowed and tried. It doesn't prove that the data came back.
- When the owner wants refusals on record too, the part that decides has to save them. A "no" that was only returned is not a record.
- A hit in a cache is an access too. So is a read by a job, an export or an admin tool. Close every way to the data that goes around the owning part, such as a general database login.

With other methods
- Fits: `cache/domain/domain_driven.md` and `cache/deployment/modular_monolith.md`. They give each business rule an owner. The policy runs around the entries, and decides nothing for the owner.
- Fits: `cache/dependencies/hexagonal.md`. Ports and adapters give a policy visible places to attach.
- Fits: `cache/contracts/contract_first.md`. It settles what "moved" or "accepted" means before anybody selects a place.
- Fits: `cache/contracts/event_driven.md`. It brings the real result when that is settled only after the reply.
- Take care: `cache/data/functional.md`. It promises functions without side effects. Keep hidden logging out of them, and wrap the edge of the application instead.
- Clashes: weaving and `cache/contracts/component_based.md`, which wants every need declared. Let the provider do the logging, and let its contract suite prove it.

## Rules
The developer has the same rules under the same numbers.

1. **Decide what counts as one, and what starts and ends it, before you choose a mechanism.** A request that comes in, an admitted request, an attempt and a delivery are four different things. The design gives each series one of them.
2. **Write down what the policy covers, and what it leaves out on purpose.** Name the overloads, the helpers, the previews, the later entries and the recorder itself. An entry that comes later stays out until somebody has looked at what "admitted" and "retry" mean there.
3. **Select by a named operation or a marker with a stated meaning, not by where the code happens to live.** Check one place that must match, and one nearby that must not. An exact list needs an edit for each new entry. A pattern picks up new helpers without one.
4. **State the order of the layers, and prove it with a failure that is retried.** A timer outside the retry measures the request. A timer inside it measures each attempt. When you need both, design two series with two names.
5. **Count requests by their own identity, not by how often a method ran.** One request can run a selected method several times.
6. **Give each event exactly one producer.** During a changeover, the second one writes to a separate series.
7. **Let a best-effort policy fail without changing the result.** The caller gets the original result or the original error. An error from the recorder must never look like a failure that may be retried.
8. **Put a required check or record in the part that owns the protected thing.** When the check or the record fails, the action stops. Don't hide this duty in a policy that is allowed to fail.
9. **Let the policy see only what it needs.** An opaque number, a duration and a coarse result are usually enough. A request number doesn't prove who is asking.
10. **Keep the state of one request inside its own call, never in the shared aspect.** Two requests at the same time would overwrite each other.
11. **End a measurement at the event that was promised, not at the return of the call.** When the work finishes later, only the part that records the finish can tell.
12. **Ask the owner of the write whether a change was saved.** An error can mean "not saved", and it can mean "saved, but the answer got lost". The design says which errors may be retried, and which ones need this question first.
13. **Prove coverage on the installed program, on every route.** A test of the wrapper or the advice alone proves only its logic. The design says which runs count as proof.
14. **Don't read a missing record as a zero.** The work may not have happened, the producer may be missing, or the record got lost. Say which one it is, or say that nobody knows.
15. **Fix the recording settings of a request when it is admitted.** They stay the same until it ends, through a release and through a rollback.

When the config locks this method, these rules hold and the policy has its own design entry. The mechanism stays open, unless the tool itself is fixed.

## Steps
1. Find the decision that repeats. Take one likely change to the policy, such as a new kind of result, and list the parts that would have to change.
2. Agree on the event with the owner: the unit, the start, the end and the names of the results.
3. Decide what happens when the policy itself fails.
4. List the routes, and write down what matches and what stays out.
5. Draw the order of the layers. Walk a failure through each boundary.
6. Ask whether one shared entry can own the whole interval. If so, an ordinary call there is enough. Leave out step 7, and write down the rest all the same.
7. Choose the mechanism with `cache/contracts/which_one_fits_cross_cutting_concerns.md`. Hold the event, the order and the failure rule fixed while you compare.
8. Decide how coverage gets proved at each release, and who does it.
9. Write down the reason, and what would change the choice.

## What to write in the design
"Use a timing aspect" isn't a design. It says neither what to count nor how to check the count. A list of the functions that are covered isn't one either, because it doesn't say why.

The HLD names the policies that cut across the system, their order, and which of them are required. The design entry of a policy says:

| Write down | Say |
| --- | --- |
| Purpose | Which question the record answers, or which rule the check enforces |
| Unit | What counts as one, what starts it and what ends it |
| Results | The outcomes by name. A refusal isn't an error, and "unknown" isn't a failure |
| Covered | The operations and routes that are in |
| Left out | What stays out on purpose, and why |
| Order | The layers from the outside in, and what a retry repeats |
| Identity | A number for the request, for the attempt and for the event. An event that is sent again keeps its number |
| May see | The fields by name, and the ones that it must never pick up |
| When it fails | The work goes on, or the work stops |
| Proof | Which runs on the installed program show the coverage |
| Reason | Why this mechanism, and what would change the choice |

A repair or a design change?
- Repair: the program has left the design, for example when a timer has slipped inside the retry. The design stays as it is.
- Design change: another unit, interval, scope, order or failure rule. You and the owner agree on it before anybody builds. Show the old and the new record of the same run side by side.
- Keep the old definition. Without it, nobody can read the old numbers.

## What to look for in a plan
- "Add logging to all service methods." There is no unit, and nothing is left out.
- Tests with one successful run and nothing else. Ask for a retry that recovers, tries that all fail, a refusal and a lost answer.
- A timer inside the retry that reports under the name of the request.
- A wrapper around a call that returns a handle, a receipt or a coroutine.
- A pattern over a package or a name. Ask for the list of what it matches today, and what it would do with the next helper.
- A test of the wrapper, and none of a real route.
- An error from the recorder that can reach the caller or the retry.
- A required record that is called "best effort".
- Whole arguments or whole results in the record.
- A start time or a request number in a field of the shared aspect.
- Two mechanisms for the same event during a changeover.
- No search for something that already records this event. Agents like to add a timer in two layers, because each one looks right by itself.

## Watch for
- "We share a helper, so it is in one place." The helper shares the code. Each caller still decides when it runs.
- An aspect that is scattered itself, because each deployment brings its own selection and its own order.
- A cache in front of the access check. A hit skips the check and the record.
- Two charts that look alike. A second delivery, an attempt that was counted as a request and two producers all show "two for one". They need three different repairs.
- An order that nobody declared. In AspectJ, the order of two unrelated aspects is undefined until somebody declares it.
- Members or interfaces that an aspect adds to other types. That is a decision of its own, because the code that uses them then depends on the woven type.
- Times that don't add up. Attempts leave out the waits, so they add up to less than the request. When attempts overlap, they can add up to more.

## Example
A parcel service lets a customer change the delivery day, on the website or by phone. The owner asks how long that takes, and how often it fails.

| Written down | For this policy |
| --- | --- |
| Purpose | Find slow and failing changes during working hours |
| Unit | One admitted change. It starts after the checks on identity and input. It ends when Deliveries gives its final answer, with all tries and waits |
| Results | moved, refused (no van that day), failed, unknown |
| Covered | The website and the phone desk |
| Left out | Requests that the checks refuse, previews of free days, the nightly route planner, the recorder itself |
| Order | Checks, timer, retry, one attempt |
| Identity | A random number for the change, and another one for each event |
| May see | The number, the duration and the result. Never a name or an address |
| When it fails | The change goes on. Lost records are looked into separately |
| Proof | A run on each route: a retry that recovers, a refusal and a preview |
| Reason | Both routes call one entry, "change a delivery". Two ordinary calls there are enough. A second entry that we can't send through this one would change the choice |

- The order: a first try fails after 10 ms, before anything is saved. The retry waits 5 ms, and the second try works in 20 ms. This design gives one record: 35 ms, moved. A timer inside the retry gives two: 10 ms failed, and 20 ms moved. The customer sees the same result both times.
- The choice turns around: later, a partner's depot software joins. Its entry does real work before it calls Deliveries. Its code is closed, but it supports weaving and marks the entry. A timer around Deliveries would start too late, and middleware never sees the call. Now one woven rule for all marked entries can earn its cost, as long as each release proves the matches.

## Done when
- The owner can say what counts as one, and what doesn't.
- Every route is either covered or left out, with a reason.
- The order of the layers is written down, and somebody has walked a retried failure through it.
- The policy is either useful or required, and what happens when it fails follows from that.
- Nothing that the policy records is on the list of what it must never pick up.
- The design says how each release proves the coverage.
- The plain way was compared, and the reason for the choice stands in the design.

## Then open
- `cache/contracts/which_one_fits_cross_cutting_concerns.md`: for choosing between calls, a decorator, middleware and weaving.
- `cache/objects/structural.md`: for wrappers, proxies and shared entries as objects.
- `subjects/security.md`: when the policy is a required check or audit.
- `subjects/what_happens_when_it_fails.md`: for retries, lost answers and unknown results.
- `cache/contracts/component_based.md`: when parts have to declare everything they need.
- `cache/judging/conformance.md`: for checking that the program still follows the design.
