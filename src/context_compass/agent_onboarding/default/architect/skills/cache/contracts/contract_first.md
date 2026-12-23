# Contract-first design: design version

Purpose
- Helps you settle what a call promises before anyone builds it, so that no change surprises a caller.

Use it when
- Something that relies on this interface can't change on the same day as the interface: an installed app, another team, an outside company, or an older version that stays in use.
- A wrong guess about an answer would hurt someone: the last item promised twice, "done" for something that only started, private data in a message.
- The system relies on somebody else's interface, and you need to know what you may count on.
- An agreed interface has to change, and you need to find out who would notice.

## Don't use it when
- Every caller changes in the same commit as the provider, and one test can check the whole result. A few lines at the operation are enough.
- The interface is still being found, and changes every week. Build first. Write the contract when its shape settles, or when the first outside caller appears.
- It is simple data entry, and the shape of the data is nearly the whole promise.
- It is a private helper with one obvious caller. Write contracts for what other people's code relies on.
- It is a prototype or an internal tool, without outside callers and without regulated data.

If all of this is new to the project, don't start with the whole method. Start with the table of outcomes, and with the expectations of one caller: what it sends, and only the parts of each reply that it uses.

## Ask first

| Ask the owner | What the answer decides |
| --- | --- |
| Which apps, teams or companies use this? Can you change all of them on the same day? | Whether you need this method, and how long an old version has to work |
| When someone sees "reserved", what may they count on? What goes wrong if it isn't true? | What each outcome means. These words belong to the owner |
| The connection drops right after someone presses the button. What should they see, and who can tell them what happened? | The rules for silence |
| Is it enough that we handed the message over, or does it have to arrive? | Whether you need two outcomes, and what you can promise at all |
| Who may ask for this, and what must never show up in an answer? | The refusals, and the list of what is forbidden |
| When this changes, what may it cost people who still have the old version, and until when? | The end date of an old version |

Then ask both sides to finish a sentence:
- Each caller: "As soon as I see ___, I will ___."
- The provider: "I can promise ___ by then, assuming ___."

When the two don't meet, a better name doesn't help. Either the provider promises more, or the caller does something else. Write down which one, who decided, and why. For a caller inside this system, answer from its design entry. For an outside caller, ask whoever answers for it.

## What it costs
- **Time before the first result.** Questions, examples and a review come before any code.
- **Decisions before there is proof.** A promise that was agreed wrongly is expensive to change, because this method makes changes hard on purpose.
- **Things to keep current.** The contracts, the list of callers, and what each caller expects. A contract that nobody checks drifts away from the code, and then it misleads.
- **Agreement for every break.** Whoever answers for a caller has to agree, and somebody has to watch the old version until it is gone.
- **Stored answers.** A safe repeat needs a stored answer, and a time when it may be deleted.

You get this for it: each side changes freely inside the promise, both sides can be built at the same time, a broken promise has a name and an owner, and a break shows up before the release.

You don't get this: its tests cover only the examples that they list. Races, effects in other parts, and private data in a reply need tests of their own.

The main alternative is **code-first**: build it, then describe it. It is faster while the interface is still being found. Its risk is that the first code decides the promise, accidents included, and that a description made from the code turns those accidents into promises.

## How it shapes the parts
- **Where a contract goes.** Wherever one part relies on another that changes separately. Caller and provider are roles in one conversation. The same part can be the provider here and the caller there.
- **Three kinds of promise** (Design by Contract). A precondition is what the caller has to make true first. A postcondition is what the provider promises after that. An invariant always holds when anyone can look, such as "never two parcels in one locker". A broken precondition is the caller's bug. The other two are the provider's.
- **Who guards a shared rule.** The part that can check it and act on it in one step. The rule about the lockers belongs to the part that owns them. No caller can guard it.
- **Tolerant or demanding.** A tolerant operation takes any request, decides, and reports a refusal as a normal outcome. Use it for outside callers and for shared state. A demanding operation relies on what the caller has checked. Use it inside one program, where the caller can keep its side.
- **A way to ask later.** Across a network, an operation that must not run twice also needs a look-up: what happened to my request?
- **Outside providers.** Keep "handed over" and "arrived" as two facts in the part that calls them. You can't promise your callers more than the provider promises you. If it recognizes a repeat for one hour, you can't safely repeat after that hour.
- **Messages on a queue.** Also say what a message identifies, what it doesn't promise, and what the reader does with a second, late or out-of-order copy.
- **Promises about many calls.** "99 of 100 pickup messages go out within ten minutes" is not a promise of one call. Make it a goal of its own (a service-level objective): what is measured, out of what, how much is enough, who looks at it, and what happens after a miss. Inside the contract of one call, it would turn every slow call into a broken promise.

## Rules
The coding version has the same rules, with the same numbers and the same words.

| # | Rule | Why, and when it applies |
| --- | --- | --- |
| 1 | Nobody builds either side before the contract is agreed. | Otherwise the first code decides the promise. This covers the operations that you need now, not every future one |
| 2 | Say what each outcome lets the caller do next, not only its shape. | "Sent" can mean "handed over" or "arrived". The type is the same. What the caller may do isn't |
| 3 | Demand from the caller only what it can make true and keep true until the call. | "This is a known size" passes. "A locker is still free" fails, because someone else can take it in between. Turn it into an outcome |
| 4 | Say what stays unchanged, and what must never appear. | Otherwise an operation that also wipes a neighbor's record keeps its contract, and so does a message with private data in it |
| 5 | Give every kind of refusal its own answer. | The next step differs: fix the request, stop, or choose again. Where it is private that a thing exists, "not yours" and "doesn't exist" get the same answer |
| 6 | Silence means unknown, not failed. | The request never arrived, or it still runs, or it is done and the reply got lost. The caller can't tell which. Say what it may do that is right in all three cases |
| 7 | One request key for each thing the user means to do, and the same key on every repeat. | For operations where a second run does harm. An operation that only sets a state can be repeated without a key, as long as its side effects follow the change and not the request |
| 8 | Keep "accepted" apart from "done". | When the request itself still waits, answer "accepted" and name the place where the caller can read its state. When the thing already exists and only waits for a payment, answer "created" and give it that state |
| 9 | Check outside input at the edge, with code that always runs. | Assertions find bugs in your own code, and can be switched off. Whether someone may do this is a separate question, and neither of the two answers it |
| 10 | A replacement may not demand more, and may not promise less. | For a new supplier, a new release and a new version. Matching types don't show it |
| 11 | Refuse request fields you don't know. Ignore reply fields you don't know, and have a safe default for values you don't know. | An ignored request field hides a typo. An ignored reply field lets the provider add things. The price: a caller can't send a new optional field before the provider accepts it |
| 12 | Never give an old name a new meaning. | Old callers keep acting on the old meaning, and no check of the shape sees it. Add a new state or name, and give the contract a new version |
| 13 | Only whoever answers for a caller changes what that caller expects. | The expectation is the warning. Copying the new reply into it switches the warning off |
| 14 | Say in the first version which lists of values can grow. | For values in replies. Now it costs one line, and later a new version. Close a list only when you control the whole set |

When the `contracts` setting locks this method, the order and the discipline are fixed: the contract comes first, the callers are known, the code is checked against it before every release, and no promise changes without a decision. These may still vary: the format (an OpenAPI file, another language, or tables), the tools, whether assertions stay on in production, how versions are numbered, and how many routines inside a program get a contract.

## Steps
1. **List the callers.** For each one: who answers for it, which operations it uses, what it decides with the answer, which versions are in use, and what it does with a value that it doesn't know.
2. **Get the two sentences** from every caller and from the provider. Settle each gap.
3. **Write the contract.** For each operation: who may call it, what it needs, every outcome, every refusal, what a repeat does, and what must never appear.
4. **Write one example for each outcome.** Each caller marks the examples and the fields that it relies on. These are its expectations, often called a pact. Later they become tests that run against the real provider (consumer-driven contract tests).
5. **Review it before there is code,** with the callers, and with the owner for the meaning of the words. For each question, write down the decision, who made it, and what would reopen it. An open question gets a name beside it.
6. **Give it a version, and hand it over.** Now both sides can be built at once. The callers work against a stand-in that answers with the agreed examples.
7. **Sort every later change** before anyone builds it.

| The change | What it needs |
| --- | --- |
| **Inside.** Every promise is kept: a faster search, or a fix where the code broke its own contract | The usual check of the plan. Every caller's expectations still pass |
| **Compatible.** A new promise, and no weaker one: an optional field, a new operation | A line in the design, a new minor version, and a word to the callers |
| **A break, or a new meaning** | A decision before the code: which promise changes, the options, a plan for each caller, the agreement of whoever answers for it, the proof that it is safe, a major version (or a transition that moves every caller first), and an end date for the old behavior |
| **From outside.** A provider changed its contract | Read the change against the promises that you wrote down. If one of them is gone, your own design changes |

What keeps callers working (backward compatibility):

| | Fine | A break |
| --- | --- | --- |
| In requests | A new optional field. A required field becomes optional. One more accepted value | A new required field. A field or value is no longer accepted. Stricter checks |
| In replies | A new field. An optional field is now always sent. One value fewer | A field is removed or renamed, or may now be missing. One more value, unless the contract said that the list can grow |
| Anywhere | | A new meaning for an old name |

When you can't avoid a break:
1. Look for a new operation beside the old one first.
2. If a second version has to run beside the first one, give the old one an end date from the start.
3. Settle how the provider tells old callers from new ones. New callers ask for the new version. Whoever doesn't ask gets the old behavior. Let every caller send its own version from the first release on, or nobody can count the old ones.
4. Give the owner the options: old callers keep the old behavior until the end date, or they get a clear refusal, or the change waits until they are gone. Sending the new meaning to old callers isn't an option, because they act on it as if nothing had changed.
5. Say what happens to data that already exists.
6. Name the proof before there is code. The old expectations still pass for old callers, and the new ones pass for new callers. The invariants still hold. A request without a version gets the old behavior until the end date, and the refusal after it.
7. Remember that an old app can only show what it was built to show. Put a "please update" screen into an early version, before you need it.
8. Watch who still uses the old version. End it only when whoever answers for each caller has agreed to the date. For an installed app, that is the app's owner, not every user. An announcement isn't an agreement. No new caller may start on the old version.

When you are the caller and somebody else owns the interface, turn it around. Read their contract with the same questions. Write down the exact promises that you rely on, and the version of their terms. What it doesn't say isn't promised.

## What to write in the design
- **HLD:** which boundaries have a contract and why, who relies on each one, how versions are numbered, and how an old version ends.
- **SDD of the provider:** the contract with its version, the list of callers, one example for each outcome, the decisions with what was rejected, and the open questions with a name beside each. When a contract file next to the code holds the exact fields, name that file here, and don't list the fields twice.
- **SDD of a part that calls an outside provider:** the promises that it relies on, the version of their terms, what they say about repeats, and whether they report "accepted" or "arrived".
- **Design entry:** the promises and the rules that always hold, in the owner's words, that the part uses contract-first design, and where its contract is.
- **Design ticket:** the contract version, the operations that may change, and the callers whose expectations still have to pass. That turns "don't break anything" into something that a developer can check.

Where a second run could do harm, answer all nine questions. "It is idempotent" (safe to repeat) answers none of them, because providers mean different things by it.

| Question | An answer that works |
| --- | --- |
| Who makes the request key? | The caller, once for each thing the user means to do |
| For whom does the key count? | Only for the caller that sent it |
| What is the same request? | The same key, the same caller and the same content |
| What does a repeat get? | The first answer, unchanged. It is a receipt, not news about the state now |
| The same key with other content? | A refusal. It is a bug in the caller |
| A repeat while the first attempt still runs? | "Still processing, look it up." This answer isn't kept |
| Which answers are kept? | All that were decided after the work began, refusals too. The refusal of an invalid request isn't kept, so that the caller can fix it and use the same key |
| For how long? | Clearly longer than callers may repeat. For example, kept for seven days, and repeated for one day at most. Work out your own numbers. Another company's limit says nothing about yours |
| How does the caller find out what happened? | A look-up by key: the first answer, "still processing", or "not known". After the limit, "not known" doesn't prove that nothing happened |

## What to look for in a plan
- It names the contract version, the operations that it touches, and the callers whose expectations have to pass.
- "Check whether it is free, then reserve it", in two calls. Send it back: one step, inside the provider.
- A retry that makes a new key, or a time limit for repeats that is longer than the provider's memory.
- A changed expectation of a caller that isn't on this ticket.
- "It only adds a field", or "it still parses". Ask what every caller decides with this answer.
- Assertions that check data from outside.
- A new supplier that fits "because the types are the same". Ask two questions. Which valid calls would it refuse? Which promised results could a caller lose? One yes is a break.
- A contract that gets generated from the code.
- Contract tests that try to prove a business rule. They check the messages. The provider's own tests check its rules.
- The same check in every layer. Say which side owns it.

## Watch for

| You see | What it means |
| --- | --- |
| A tidy contract file that is younger than the code | It describes the code. Nobody agreed to it. Check its promises with the callers before you rely on it |
| A caller that isn't on the list | Every "nobody uses this" so far was a guess. Add it before the next change |
| Someone suggests a stand-in during an outage: "we just send everything by email" | It may be right, but it isn't a replacement. It changes what people were promised, so the owner decides |
| One status word for two states | Someone will read the better one. Split it |
| Several versions and no end dates | Nobody will dare to delete the old code. Count who still uses it, and agree on a date |
| Two sentences that don't meet, and a proposal for a new field name | The gap is in the promise, not in the name |

## Example
Couriers of a parcel service reserve a locker in an app. The app is installed on phones, so old versions stay in use.

| Caller | Who answers for it | What it decides with the answer | Versions in use | A value that it doesn't know |
| --- | --- | --- | --- | --- |
| Courier app | The app's owner | Which locker the courier drives to | Several at once | Shows "wait for our message" |
| Counter screen | This system | Which locker the clerk opens | One | Shows "ask a colleague" |
| Pickup messages | This system | Where the customer has to go | One | Open. Settle it before version 1.1 |

- **The design entry says:** "A locker never holds two parcels. 'Reserved' means that the locker is held for this parcel until the courier comes. A refusal changes nothing. No answer says what is in a parcel."
- **One line from the review:** "May the app show the locker number when it sees 201? Yes. The owner decided. Reopen this when a locker can be held without being final."

| Outcome of "reserve a locker" | What it means | What the caller does next | Repeat with the same key? |
| --- | --- | --- | --- |
| 201 reserved | The locker is held for this parcel | Shows the locker number | Yes, it gets the same answer |
| 409 no free locker | None was free when this was decided | Offers another size. A new try is a new request with a new key | Yes, it gets the same answer |
| 409 still processing | The first attempt isn't finished | Waits, then looks it up | No, it looks it up |
| 422 invalid request | A field is missing or unknown, or a value isn't allowed | Fixes it | Yes, once it is fixed |
| 422 key reused | The key came back with another parcel or size | Reports a bug in the caller | No |
| 403 not allowed | A courier reserves in the name of another company | Nothing | No |
| No answer | Unknown | Looks it up by key. "Not known" and less than a day old: sends it again. Older: says that it isn't confirmed, and who can check | Yes, within a day |

Later, large lockers start to cost money:
- **The change.** The answer 201 gets a new field `state`. It can say `awaiting payment`, and without payment the locker is free again after two hours.
- **What the checks say.** All green. The reply only gained a field.
- **What the list of callers says.** The app decides "reserved" when it sees 201. A courier with an old version would drive to a locker that is gone. So 201 has a new meaning, and this is a break.
- **The decision.** Version 2 has the new state, and says that the list of states can grow. New apps ask for version 2. Old apps get large lockers for free for four more weeks, and after that a refusal. The owner decided what this costs the couriers, and the app's owner agreed to the date.

## Done when
- Every outcome has a next step for the caller, silence included.
- No demand on a caller depends on something that someone else can change.
- Every caller is on the list, with what it decides. What isn't known yet is an open question with a name beside it.
- What must never appear is written down.
- The nine questions are answered wherever a second run could do harm.
- The version, the lists that can grow, and the way an old version ends are written down.
- The callers saw the contract before there was code, and the record shows it.

## Then open
- `cache/contracts/api_design.md` when the interface crosses a network, for methods, errors, lists and versions.
- `cache/contracts/service_oriented.md` when nobody can answer for the whole result.
- `cache/contracts/component_based.md` when a provider has to be replaced while work is running.
- `cache/contracts/event_driven.md` when the other side reacts to messages.
- `cache/people/behavior_driven.md` when an example shows that people disagree about a rule.
- `cache/failure/resilience.md` for timeouts and retries around a provider that fails.
- `subjects/rules_that_must_never_break.md` when a rule about shared state needs its one place.
- `subjects/record_a_decision.md` for a break that the owner accepted.
