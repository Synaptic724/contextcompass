# Patterns: design version

Purpose
- Choose a pattern only for a promise the plain way can't keep, and say what it costs from then on.

Use it when
- Something has a status, a history, readers with needs of their own or steps that can fail apart, and a field, a function or one save won't do.
- The owner asks for "the history". Often a log is enough.
- A plan names a pattern, and you have to see which promise it could break.

Don't use it when
- A value may change at any time, such as a preference. That's a field.
- The steps run in a row inside one request. That's a function.
- The pattern stays inside one part and changes none of its promises. That's for whoever builds it to choose.

Ask first
- "If the balance and the list of changes disagree, which one do you go by?" The balance: current rows with a log. The list: event sourcing, or a table of movements that the balance is built from.
- "Which question about the past did you really have to answer, and how often?" Who changed what: a log. What we knew on a date, with corrections, again and again: compare a log that keeps both dates with event sourcing.
- "What does someone do right after seeing this answer?" Act on it: read it from the record that decides. Pick something to try: it may be late, within a limit the owner sets.
- "What may never happen, not even for a moment?" Everything the rule covers goes into one save.
- "What must we be able to delete?" Something the history needs: a small log, or a smaller promise about the past.
- "Who rebuilds and repairs it?" Nobody has the time: the plain way.

What it costs

| What you want | The plain way | The pattern, and when it earns its place | What you owe from then on |
| --- | --- | --- | --- |
| The answer depends on what already happened | A field and a condition | **State machine**, when several of these hold: the thing lives long, requests come from several places, time changes the answer, a wrong change is costly, someone has to check the rules | A full table, one way to change the state, and tests from the table |
| The past can be explained | Current rows, and a log entry in the same save | **Event sourcing** (saved events are the truth, and the current state is rebuilt from them), when people keep deciding from the past | Code that reads every old event format, version checks, rebuilds that send nothing, and deletion from every copy |
| Readers get an answer in their own shape | One model with a narrow query | **CQRS** (readers get a model of their own), when what people look for and what the rules decide change for different reasons | One more contract. If the model is stored, its upkeep too |
| A job gets finished, though its steps can fail apart | One save | **Transactional outbox** (the open work is saved with the change, and a worker does it afterward), when a step can't be part of the save, such as a payment at a provider | An owner for the open work, safe repeats, and a way to find out what happened |

CQRS doesn't need a second database. Take the first step that keeps the promise:
1. One model, with a narrow query and an index.
2. A read model, computed on request from the same tables. It's current, with nothing to keep in sync.
3. A stored one, updated in the same save, when computing it costs too much and the answer must be current. Every writer keeps it up, and when it breaks, the change fails too.
4. A stored one in the same database, updated afterward, when the answer may be late.
5. A store of its own, when on top of that reads still slow the writes after better queries, readers need a special search engine, or a rule demands isolation.

From step 4 on, someone owns the delay, the rebuild and the fallback.

How it shapes the parts
- One record decides. A read model never accepts a change. "Available" in a search is a reason to ask, and the deciding part checks again when it saves.
- What has to hold at the same moment goes into one save. With event sourcing, that also sets the size of a stream (the events that are checked together). Two streams can both sell the last seat.
- Only the part that needs the pattern gets it. At its border, things arrive late or in the wrong order.
- A thing that starts and ends on its own gets its own lifecycle. A payment can outlive its order, so it isn't a status of the order.

Rules

For a lifecycle:
1. **Only transitions change the state.** A screen, a script or an import that sets the status goes around every rule.
2. **Every pair of state and event is a change, a repeat or a refusal.** A repeat asks for what's already true, so nothing happens and nobody sees an error. A refusal says why. Timers count too. An empty cell is a question for the owner, never a guess.
3. **A fact is a state only when it changes what can happen next.** Otherwise it's data. Write what each state doesn't mean: "sent" says that the provider took the message, not that anyone read it.
4. **A rule about many records is kept where they are saved,** by a constraint, or by a lock or a version that covers all of them. An earlier check is only a warning, because two requests can both pass it. List the states that count for the rule, and decide again when one is added.
5. **Stay with a flat table** until rows repeat the same transitions, independent concerns multiply them, or an interruption has to return to where it was.

For a history:
6. **Every writer saves the log entry together with the change,** imports, corrections and repairs included. With one way around it, the rows are right and the past is wrong.
7. **Keep two dates when corrections matter:** when it was recorded, and when it applies. Keep a statement the way it was sent.
8. **Decide what must be deletable before the first event is saved.** An event that says "hide this" leaves the old copies where they are.

For readers:
9. **Give a late answer two limits:** how long a sold item may still show, and how long one that's free again may stay hidden. Nobody complains about the second. The customer just leaves.
10. **"Did my order go through?" and "How is it now?" are two questions.** A receipt only answers the first.

For one job in several saves:
11. **Work that's owed is saved together with the change that caused it.** Otherwise a crash between the two loses it.
12. **A lost reply means "unknown",** neither yes nor no. Sending again is only safe while the provider still knows the idempotency key of the first request.
13. **Repairing it later doesn't keep a "never".** Accepting two bookings for one room and canceling one is a break.

Steps
1. Write the promise in the owner's words, and the failure it must survive.
2. Design the plain way first, with the same promise, failures and privacy.
3. Look for a real case that it can't handle. Without one, stay with it.
4. Show the owner what it costs from then on, and what would reverse the choice.

What to write in the design
- Each pattern: its promise, the plain way you compared, its cost, and what would reverse it.
- Lifecycle: whose life, from when to when. The events and who sends them. The table, and what each state means. Each guard (the condition on a change), who decided it, and which clock it reads. The rules about many records, and what enforces them.
- History: which record decides, which questions it answers, what can be deleted, and from which copies.
- Readers: what they may do with the answer, its limits, what they see when it's late or down, and who rebuilds it.
- Several saves: what's saved together, who finishes the rest, and what "unknown" leads to.

What to look for in a plan

| The plan has | The rule | Ask |
| --- | --- | --- |
| An interface, a base class or a factory | A pattern needs a case that exists today | Which case, or which agreed requirement? |
| One class for each variant | A check that every variant must obey stays outside the variants | Can a variant skip it? |
| A cache or a proxy | A proxy protects only what can't be reached around it | Who checks permission and age on a saved answer? |
| Wrappers | The order of the wrappers is part of the contract | Does the log count requests or attempts? What if the log fails? |
| An adapter | Never invent a fact that the supplier didn't send | What comes back when the provider doesn't say? |
| A listener | A listener only hears what it can afford to miss | What if it's closed, or the program restarts? |
| A singleton or a lock in memory | A rule about many records is kept where they are saved | What stops a second process? |

Watch for
- Events for other systems, taken for event sourcing. Ask which record can rebuild the other.
- Yes-or-no fields that can't all be true together: a lifecycle nobody wrote down.

Example
- A shop owner asks for "the whole history".
- Orders: the only real question was who changed an address. Current rows and a log.
- Gift cards: the bookkeeper rebuilds past balances by hand every month, after corrections. The movements become the truth.
- What it costs: a payment by gift card can arrive after its order has expired. The design keeps the order closed and owes a refund.

Done when
- The owner can say what each pattern buys and costs.
- For each fact it's clear which record decides.
- No cell is empty, and each step that can fail apart has an owner and an answer to "unknown".

Then open
- `cache/storage/which_one_fits_history_or_current_state.md` or `cache/storage/which_one_fits_separate_reads_and_writes.md` when it's a close call.
- `cache/storage/event_sourcing.md` or `cache/storage/cqrs.md` once it's chosen.
- `cache/describing/state_machines.md` for a lifecycle.
- `subjects/what_happens_when_it_fails.md` for one job in several saves.
- `subjects/rules_that_must_never_break.md` for rules about many records.
- `cache/objects/behavioral.md`, `cache/objects/creational.md` or `cache/objects/structural.md` when a plan names an object pattern.
- `cache/screens/which_one_fits_structuring_a_user_interface.md` when a screen has to follow changes, or keep half-typed input.
