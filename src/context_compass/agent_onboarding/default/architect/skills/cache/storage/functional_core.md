# Functional core, imperative shell: design version

Purpose
- Helps you decide which rules become pure decisions, what the code around them has to guarantee, and what only the owner can settle.

Use it when
- Several ways in, such as a website and a phone desk, share a rule, or somebody will ask later why it answered the way it did. Those rules need this most.
- A rule depends on a deadline, an order or a draw.
- Several rules affect each other, and they change often.
- The owner asks for "dependency rejection" or an "impureim sandwich" (gather, decide, act). It's the same idea.
- Existing code shows several of these together: the same rule in two handlers, a rule's test that needs a database or a changed clock, a message that goes out above the commit, bugs that only appear around midnight, on a second try or under load. One of them alone is weak.

## Don't use it when
- The part is forms over data: store, list and edit, with few rules. A plain handler is right.
- The work is mostly one outside call after another, with little to compute in between. The core would be a few lines, and the shell the whole thing. Take direct code with one small pure helper.
- The rule has one caller, hardly ever changes, and nobody will ask about it.
- Something smaller does the job:

| What you need | What is enough |
| --- | --- |
| A rule depends on the time, and can't be tested | Pass the time in as a parameter. That's the smallest form of this pattern, and often all of it that you need |
| A value depends on a type | A table |
| A few settings differ by caller | Parameters with defaults |
| Tests have to replace the database or a provider | Hand them to the procedure as arguments (dependency injection) |
| No two rows may clash | A database constraint, where the database can express it. The handler reports the refusal |

- Ask for two things even when you turn the pattern down: the time comes in as a value, and a result has a name instead of True or False. They cost almost nothing.
- The heavier forms need a reason today. A rule with one caller and no deadline needs no catalog of effects, no step function, no rounds and no interpreter.
- A second caller can often call the same procedure. When a third one would copy the rule, lift it out.

## Ask first

Ask the owner:

| Question | What the answer settles |
| --- | --- |
| "Which moment counts: when the person did it, when we received it, or when we got around to it?" | The one moment that goes into the rule. With the received moment, a retry gives the same answer, and somebody has to save the first arrival. The processing moment is simpler to build, but a hiccup on our side can change a person's result |
| "Who will ask why, and how long after?" | Which facts and which version of the rule are kept with each decision, who may see them, and when they go |
| "When the rule changes, which one counts for a request that came in before?" | The version of the rule that each request carries |
| "When two are equal, who goes first?" | The tie-break. Without one, the order in storage decides. If chance should decide, the shell draws once and saves the draw |
| "What does each 'no' mean to the person, and what can they do next?" | The named results and their reasons |
| "What do we say when something was down and we couldn't decide?" | A result of its own, apart from every refusal |
| "What is a message still worth when it's late?" | A small rule of its own: send it, drop it, or give it to a person |

Have a developer find out, from the code and the providers:
- What else can change these facts between the read and the save? Look at other channels, jobs, and things that many records share. This sets how wide the **guard** is: a version check or a constraint that refuses the save when a fact has changed, or a lock that's held from the read to the save.
- Does each provider honor a repeated request key (an idempotency key), so that a second send does nothing? Can you ask it what happened? Until you know, the promise is "at least one attempt", and the question stays open in the design.
- Which facts are slow, remote, sensitive or often not needed? They decide how many rounds there are.

## What it costs

| | Plain handler | Functional core and shell |
| --- | --- | --- |
| Reading the code | One place for each request. Copies of a rule drift apart | One place for each rule. Two places for each request |
| Testing | A rule's test needs stand-ins | The rule is tested with values. The shell still needs the real database, and failures on purpose |
| Reads | Only what each branch needs | Gathers before it decides. It can read more than it uses, and early facts age while later ones are fetched |
| Explaining | Running it again reads today's data, and sets off its effects | Can be replayed from the facts that were saved. Those facts then need access and retention rules |
| Privacy | Sensitive reads can sit anywhere | Sensitive reads sit only in the shell, where each one can be logged |
| First delivery | Fastest | A little slower. Faster once the rule is reused or changed |
| Load | Neutral | Neutral. It isn't a way to scale |

- It doesn't buy you the hard parts. The transaction, the guard, the outbox (saved messages that still have to go out) and each provider's quirks stay in the shell, as hard as before. Design them too.
- For many handlers, the rules are a few lines and the effects are the problem. There it adds types and a second place to read, and solves nothing.

## How it shapes the parts
- The **core** holds the decision. It gets values and returns a named result. The **shell** is the code around one operation. It gathers the facts, calls the core, and saves and announces the result in a safe order.
- Every way in uses the same decision through the same shell. The website, the call center and the nightly job differ only in how they ask and what they show.
- Three things cross the line. **Facts** go in: everything that the decision may depend on, and nothing else. A **result** comes out: one of a few named kinds. Inside it are the **effects** that are wanted, described as plain values.
- What the shell saved as "still to send" is sent by a **relay**, a small shell of its own. What the relay does with a late message is a small decision of its own.

**It isn't ports and adapters.** That draws a line between the application and technology. This draws a line between decisions and effects. A service full of ports can still decide in the middle of its reads. A core can sit in a script that talks straight to the database. Choose each for its own reason:

| | No core | Core |
| --- | --- | --- |
| **No ports** | A plain handler, for forms over data | Rules that are worth keeping apart, one database that nobody plans to replace, and ways in that can all call one operation |
| **Ports and adapters** | Several channels or outside systems, each with its own formats and failures, and thin rules | The same, with rules that are worth replaying from values |

Used together, the application service is the shell. It reads the time once through a clock port, and passes the value on.

**Take the lightest shape that does it:**

| Shape | Take it for | What it adds |
| --- | --- | --- |
| Facts in, answer out | One decision over cheap facts, with nothing else to perform | Nothing |
| A result with effects | One decision, then a save and messages. This is the usual one | Saved effects and a relay |
| Step function: a state and one message in, the next state and effects out | Many messages about one thing, where repeats and odd orders are normal | Stored state. Each message goes in once, in order |
| Several rounds: the core may answer "I need this fact first" | A fact that's slow, sensitive or often not needed. Or an outside action whose answer decides | One more place to stop halfway, for each round |
| A program of effects that the shell interprets | Almost never | A framework that the team has to build and keep |

- Gather everything at once when the facts are cheap, local and nearly always needed. Go in rounds when one of them is slow, remote, sensitive or often not needed. Read the slow, stable fact first and the fast-changing one last.
- When an outside action decides, such as a payment, split the operation:
  1. The first round says "yes, once it's paid", and the shell saves a hold.
  2. The shell calls the provider with a key made from the hold, and with no transaction open.
  3. The second round turns the answer into a confirmation or a release. Announcements wait for this second save.
  4. If the reply is lost, the shell asks by the key. If there's no answer at all, the result is "pending", never a refusal.

## Rules
The developer's version has the same rules, with their reasons in code. One to four make it a functional core. Five to nine keep its shell safe.

1. **The core touches nothing outside itself.** No database, network, file, setting, logger, clock or random number. *In the design:* list every fact that the rule needs. One that's missing from the list ends up as a hidden read.
2. **The core receives everything as values.** Facts come in immutable, already turned from rows and messages into the core's own types. No connection, no clock object, and no object that loads data when you touch it. *In the design:* name the facts in the owner's words, not as tables.
3. **The core returns, and never performs.** What it wants done comes back as a plain value inside its result. *In the design:* list each effect with what it needs to know, and who carries it out.
4. **The shell decides nothing about the business.** Its branches are about effects: which one to carry out, whether the save went through, whether to read and decide again, and when to give up. *In the design:* a condition on a product type or a deadline is a rule, and belongs to the core. A condition that checks a fact again at the save is a guard, and belongs to the shell.
5. **One decision uses one moment, and the design says which.** This applies when the rule depends on time. *In the design:* the owner chooses the moment. When it's a past event, a retry of the same request uses it again.
6. **The save is guarded against every fact that the decision used.** A fact that nobody can change any more needs no guard. *In the design:* include what many records share. A right decision for each of two customers can still give both the last place.
7. **Nothing is announced before it's committed.** What has to follow the commit is saved in the same transaction, in an outbox. This applies as soon as the shell tells anybody anything. *In the design:* promise at least one attempt. Exactly one needs a provider that honors a repeated key.
8. **"We couldn't decide" is never reported as a refusal.** A refusal is a decision from good facts. *In the design:* there's a third answer next to yes and no.
9. **After a lost reply, ask what happened. Don't decide again.** This applies when a save or an outside call may have gone through. *In the design:* each request carries a key, and its first result is kept under that key. Say whether that covers refusals.

A core with an unguarded save, or with a message above the commit, is still this pattern. It has a defect in its shell. Ask for the shell to be fixed, and leave the core alone.

## Steps
1. List the operations of the part. In each, mark what observes, what decides, and what changes something. Usually only a few lines decide.
2. Say which decisions get a core, and why: shared by several ways in, tied to a deadline, or to be explained later. Say which ones stay a plain handler.
3. For each core, list the facts, who observes each, and whether a retry may use it again. An observation that nobody can amend is used again. Everything else is read again. That includes facts about the past that can still be corrected, such as "how often this customer canceled".
4. Settle with the owner which moment counts, how ties break, what each refusal says, and which version of a rule applies.
5. Name the results, with "couldn't decide" apart.
6. For each fact, write down what protects it at the save.
7. For each effect, write down where it's saved, who sends it, and what you can promise.
8. Choose the lightest shape. Decide about ports separately.
9. Write down what would make you take it out again.

## What to write in the design

In the HLD or the SDD, for each decision:
- which ways in use it, and why it has a core
- the facts, each with who observes it, what a retry does with it, and what guards it at the save
- the moment that counts, and who saves it
- the results, each with its meaning and what the person sees
- the effects, each with where it's saved, who carries it out and what's promised
- how long the facts and the rule version are kept, when decisions have to be explained
- what shows that the code has left the design: a core that imports a database, a clock or a logger
- the options that you turned down, and the open questions, such as "does the provider honor a repeated key?"
- what would reverse it: the core only passes things through, the work has become a chain of outside calls, or the shells are harder to follow than the handlers were

In the design entry, say what must stay true. For example:
- "The same facts give the same answer, whichever way the request came in."
- "The cutoff counts from the moment the request first arrived, also when it's tried again."
- "Two bookings never share the last free space."
- "Nobody is told about a booking that isn't saved. Each booking gets at least one attempt to tell the customer."
- "Every refusal has its reason. When we couldn't decide, we say that instead."
- "Each refusal can be explained for two years, from its saved facts and the rule that applied."

Name the functional core in the entry. The project manager copies it to the design ticket, and that opens the versions of the other roles. The entry's line "Details" says where the facts, the results and the effects are, because the developer builds from them.

## What to look for in a plan
- **The core's parameters.** Are they all values? A clock, a connection, a session, or a record object that loads its fields on demand sends the plan back.
- **The moment.** Does the plan name the one from the design, and where a retry finds it? "We read the time" isn't an answer.
- **The results.** Do they have names and reasons? With True or False, the shell has to work out the reason again, and then it holds a rule.
- **The shell's branches.** Is there one on a product type, an amount or a deadline?
- **The guard.** Ask for the list: each fact that the rule reads, and what protects it. Are the shared ones on it?
- **A save that the guard refuses.** Read again, decide again, stop after a few tries, and report a failure. Never a refusal.
- **Messages.** They're saved with the change and sent afterward. "Send it right after the commit" loses the message when the process stops in between.
- **Outside calls.** None while a transaction is open.
- **A lost reply.** The key is looked up first, in the same transaction as the save, and gives back the first result.
- **The shell's tests.** The real database, two writers at once, a failure before the commit, and a stop right after sending. Tests of the core say nothing about any of these.
- **All the paths.** Old handlers, imports and admin screens reach the same rule.
- **The size.** Did the plan add types or a runner for effects that the design didn't ask for?

## Watch for
- **A guard that's too narrow.** A version on each customer misses the space in the van that all customers share.
- **A guard that's too wide.** One version over everything makes unrelated requests collide and decide again. That's cheap at a small scale. Where it isn't, keep a version for each thing that the rule reads. A fact that's read but not changed gets its version checked, not moved, and stays locked until the commit.
- **"It's pure, we inject the clock."** That makes it testable. One decision can still see two different moments, and nobody saves which one it used.
- **Objects that load data when you touch them.** Say in the design where rows become plain values. Otherwise the core queries the database, and nobody notices.
- **Explaining with today's facts.** Running the rule again on current data gives another answer, and a false explanation. A replay needs the saved facts and the rule version of that day.
- **Four things that are all called "run it again".** A replay explains, and changes nothing. A new attempt follows a save that's known to have failed. An inquiry asks what an earlier attempt did. A delivery retry sends one saved effect again. Say which one the design means.
- **"Accepted" read as "delivered".** A provider that took a message hasn't delivered it yet. A refund that was decided correctly hasn't been paid yet.
- **Two records of one status.** With a step function, the conversation has a state, and so does the order. The part that saves the change to the order is the one that announces it.
- **A difference from the old code.** When a rule moves out of old code, both run on the same facts. Each difference is a bug in the new core, or a change in behavior. A change in behavior needs the owner's yes.
- **A core that has had its day.** When it only passes values through, or serves one caller with a stable rule, fold it back into the shell. Keep the order of effects, the outbox, the request keys, the guard and the saved facts. They protected the save, not the core.

## Example
A parcel service lets customers book a pickup on the website, by phone, and at the counter of a partner shop. The rule: book up to 12 hours before the van leaves, as long as the van has room.

- **Which rule gets a core?** This one. Three ways in share it, it has a deadline, and customers ask why they were refused. Editing an address stays a plain form.
- **What the owner settled:** the moment we received the request counts. When the 12 hours change, a request keeps the rule of the day it came in. When the system was down, we say "please try again", and not "too late".

| Fact | Observed by | On a retry | Guard at the save |
| --- | --- | --- | --- |
| When the request first arrived | The receiving code, saved with the request's key | Used again | None needed. It's past, and nobody amends it |
| The 12 hours | The owner, as a rule with a version | The version for this request | None needed |
| When the van leaves | The shell, from the database | Read again | The version of that van's day. Changing the departure moves it too |
| The free weight | The shell, from the database | Read again | The same version, because all customers share the van |
| Whether this request was handled before | The shell, by its key | Looked up first | The key, saved in the same transaction |

- **Results:** booked, refused as too late, refused as full, and "couldn't decide".
- **Effect:** tell the customer. It's saved with the booking, sent afterward, and gets at least one attempt.
- **Turned down:** a version on each customer, because it misses the shared van. Ports, because all three ways in can call one operation, and nobody plans to replace the database.

## Done when
- Each decision has a core with a reason, or a line that says the plain way is enough.
- The owner has settled the moment, the ties, the refusals, and what happens to requests in flight when the rule changes.
- Every fact has an observer, an answer for retries, and a guard or a reason why it needs none.
- Every effect has a promise that its provider can keep, or an open question.
- The design entry says what must stay true, and names the pattern.
- You've written down what would make you take it out.

## Then open
- `cache/storage/which_one_fits_keeping_logic_pure.md`: you're still weighing it against plain code or ports
- `cache/dependencies/hexagonal.md`: the real problem is several channels, or systems that get replaced
- `cache/data/functional.md`: a whole part should be built from pure functions and immutable values
- `cache/failure/resilience.md`: the outbox, repeated deliveries and safe retries
- `cache/storage/event_sourcing.md`: the history of accepted changes should be the record that governs
- `cache/domain/domain_driven.md`: you're looking for the boundary of what has to change together
- `subjects/record_a_decision.md`: you're writing down the choice
