# Contracts between parts: design version

Purpose
- Settle what two parts can count on from each other, also after a refusal, a repeat or silence.

Use it when
- One part needs another part or system to decide, do or know something, and the two don't ship together.
- You have to choose between a call, a saved job, an event and shared data.
- The design says "notifies" or "syncs", but not what happens when no reply comes.
- Somebody wants to change an answer that others read, or replace the part that gives it.

Don't use it when
- One team changes both sides in the same release and can quickly test the real result. A function and one test on the real path are enough. Write the contract before another team, a partner or an installed app relies on it.
- The interface still changes every week, and every caller changes with it. Write the contract when the shape settles.

Ask first

| Ask | What the answer points to |
| --- | --- |
| Who relies on this, and can they all change in step with it? | If one can't, agree the contract before the code |
| Which part decides it, and can also prove later what happened? | That part makes the promise. If there is none, give the result an owner first |
| What does the person have to know before this interaction ends? | The final result: a call to the part that decides. "We have your request": a saved job, and a way to check on it |
| What has to be true at the same moment? | It stays in one commit, inside one part. Only what may come later can become a job or an event |
| Does the reader need the latest state, or every step? | The latest: let it ask the part that owns the data. Every step: kept events, or a history it can query |
| When it's a file: is it everything, or only what has changed? What does it mean when a row is missing? How much waits when one row is bad? | What gets ended, what stays, and how many may end at once before somebody looks. One bad row holds up itself, its group or the whole file |
| What may the other side see, and what may it keep? | See but not keep: send an identity, and let it ask. Keep: say how old the copy may get, and how corrections and deletions reach it |
| If nobody can tell whether a lost request worked, which is worse: twice, or not at all? | The owner chooses. If neither will do, find a supplier that can tell |

What it costs
- Time before the code, and upkeep after it. In return, each side changes freely inside the agreement, and both can be built at once.
- A contract that nobody checks drifts from the code, and then misleads.

How it shapes the parts

| Connection | Fits when | Leave it when | The price |
| --- | --- | --- | --- |
| **A call** to the part that decides. The plain way | The caller needs the answer now | The work may finish later, and the other side may be down | The caller waits for the other side, and fails with it |
| **A saved job** for one known worker | One later effect is owed, and the caller can go on | The caller can't go on without the result | Restarts, repeats, and somebody who looks at stuck jobs |
| **An event**: a fact that has happened | Several parts react by their own rules and at their own pace, and each has an owner | One receiver owes a step. That is a request, and the word "event" hides who owes it | Every reader handles repeats, late facts and old versions. The code doesn't show who reacts, so keep a list |
| **Shared data** | One owner, one meaning, and a real need for a common read or transaction | Readers release on their own, or every access must be checked and logged | The schema is the contract. A writer can go around rules that live only in code |

- To keep going while the other side is down, a saved job is enough. Events pay when readers have to change and recover on their own.
- A request and an event for the same work get it done twice, unless both carry the same identity.

Rules

The words in bold are the same in the coding version.
1. **Say what each outcome lets the caller do next. Fields and types give the shape of an answer, not its meaning.** "Sent" is "handed over" to one reader and "arrived" to another.
2. **Ask the caller only for what it can keep true until the call. If somebody else can change it in between, the provider checks and acts in one step, and reports the outcome.** As a precondition, "this product exists" is fine, and "it is still in stock" is not.
3. **Keep "accepted" apart from "done". The caller can ask which of the two it has.** If the thing now exists and only its business state is open, say "created" and name the state. If the request itself still waits, say "accepted".
4. **No reply means unknown, not failed. Look up the first attempt, and send it again only with the same key.** For every request between two programs that has an effect. The key is a value that the caller makes once for each thing it means to do (idempotency key).
5. **Answer a repeat the same way, and do the work once. The same key with other content is refused.** Setting a state, such as "canceled", needs no key, as long as the side effects follow the change and not the request.
6. **Give each kind of refusal its own answer: the request is wrong, the caller may not do this, or it conflicts with the current state.** If it is private that a thing exists, "not yours" gets the same answer as "doesn't exist".
7. **Never change what a published field, value or status means. A new meaning gets a new name.** Old readers still parse it, and do the wrong thing.
8. **A new version asks for no more and promises no less.** Needed as long as one reader can't change in step. A weaker promise can still be right. Then it is a change to the contract, and whoever owns the promise decides.
9. **Save a job or an event in the same commit as the change it comes from.** Only for what may come later. The rest belongs in the decision itself.
10. **Each check has one owner. The side that faces the outside checks everything that comes in.** Write down which side checks what.

Steps
1. List everyone who relies on it: what each one decides from the answer, the versions in use, and what it does with a value it doesn't know.
2. Let each side finish a sentence. The caller: "As soon as I see ___, I will ___." The provider: "By then I can promise ___, if ___." Where they don't meet, the provider promises more or the caller does less. Write down who decided.
3. Choose the connection.
4. Fill in the outcome table, as in the example, and the terms for a repeat. The owner decides what a word such as "confirmed" means to a customer.
5. Mark each list of values as closed, or as open to new ones.
6. Go through it with whoever builds each side, before any code.

What to write in the design
- **HLD:** the connection, the one you turned down, and what would change the choice.
- **SDD, or the HLD when there is no SDD:** the contract's version, the list from step 1, the outcome table, what each outcome leaves unchanged, what must never be in an answer, the end date of an old version, agreed with the owner of each reader, and the open points with a name on each.
- **Beside it, the terms for a repeat:** who makes the key, for whom it counts, what counts as the same request, what a repeat gets (also while the first one runs), which outcomes are kept, and for how long. Callers stop sending again well before the keys expire, because after that "not found" proves nothing. "Idempotent" alone says none of this.
- **Design entries of both parts:** the promises that must stay true, and where the outcome table and the terms for a repeat are. Both developers build from those.
- **For an outside system:** the exact promises you rely on, such as what a repeat gets and how long a key counts. You can't promise more than it does. Keep its words in one thin adapter.

What to look for in a plan
- Each outcome has a branch, also "no reply" and "still working on it".
- The caller saves its key before the first send. The provider saves the key, the effect and the answer in one commit.
- For a change: every reader and version in use, what each decides from the answer, and an order of release that old readers survive. "It still parses" is no proof.
- The plan doesn't change what the other side's tests expect.

Watch for
- **A first reply that promises a step which others finish later.** Promise less, or name the part that waits for the end.
- **A contract generated from the code.** It turns accidents into promises.
- **A part replaced while accepted work is under way.** The old one can still act. Switch at a quiet moment, or write how open work gets finished and counted.
- **A new field that is safe in form only.** An old reader skips "site", and sends people to the wrong building.

Example
- A shop asks the warehouse to hold stock for an order. The warehouse keeps keys for a week, so the shop stops sending again after a day.

| Outcome | What it means | What the shop does next | Send it again with the same key? |
| --- | --- | --- | --- |
| Held | The stock is set aside for this order | Confirms the order | Yes, same answer |
| Not valid | Nothing was tried | Fixes the request | Yes, once fixed |
| Out of stock | Decided on the stock at that moment | Offers something else. A new try gets a new key | Yes, same answer, even if stock came in |
| Key used for another order | The shop has a bug | Reports it | No |
| Still working on it | The first attempt runs | Waits, then looks it up | No |
| No reply | Unknown | Looks it up. Not found, and under a day old: sends it again. Older: a person checks | Within a day |

Done when
- Every outcome has a meaning, a next step and an answer to "may I send it again?", and both sides agree with it.
- The owner has settled what customers may read into the words, and the choice between twice and not at all.

Then open
- `cache/communication/which_one_fits_integrating_parts_of_a_system.md` when the connection is still open, or `cache/contracts/which_one_fits_events_or_directed_requests.md` for an event against a request.
- `cache/contracts/which_one_fits_interfaces_across_teams.md` for several teams or suppliers.
- `cache/contracts/contract_first.md` for the full method, and `cache/contracts/api_design.md` for a web API.
- `subjects/what_happens_when_it_fails.md` for a side that is slow or down.
