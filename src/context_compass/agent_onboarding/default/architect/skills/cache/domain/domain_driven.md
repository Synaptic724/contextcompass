# Domain-driven design: design version

Purpose
- Settle with the owner what the words mean, where each meaning holds, and which rules every save must keep, and put the design effort where the hard rules are.

Use it when
- People use the same word and then do different things.
- Rules interact and keep changing, and somebody who knows the work can explain them.
- Two people acting at the same moment could break a rule that may never be broken.
- An outside system's words are turning up in the design.
- The owner asks for it by name, or the design entry or the ticket names it.

## Don't use it when

- The work is forms over data, with a few checks on one record. Transaction scripts (one procedure for each operation) are enough.
- There's one hard rule, everybody understands it, and the database can enforce it for every writer. A script with a database constraint is a serious design.
- Nobody who knows the work can give time. The main input is missing. Keep the design simple, and look again when somebody can.
- A product already does it. Settle "buy or build" before you model anything. If the owner buys, model only the connection.
- It's a prototype or a short-lived tool.
- The only reason is size, load or regulation. None of these calls for it alone.

It's rarely all or nothing. The usual offer is a mix:

| Where | What to use |
| --- | --- |
| The whole system | Strategic design: a glossary, contexts (areas where each word has one meaning) and a context map (how they meet). It costs talks and a few pages |
| The parts with the hard rules, mostly the core | Tactical design: aggregates (things that one rule ties together), domain events (facts that others react to) and the rest of the patterns |
| Supporting parts | Transaction scripts behind the part's interface |
| Generic parts | Something bought, or a thin version of your own. Its words stay outside the core |

Move a part from scripts to a model when a request needs a distinction that the scripts can't express in one place, such as "is this still the same order?" The size of the code isn't the signal.

## Ask first

How to ask:
- Ask for the last real case. "Tell me about the last time a group was too full" gets more than "How does enrolling work?"
- Don't lead. Ask "What happens when a student leaves?" and not "So the seat becomes free, right?"
- Write down who said what. The person who does the work knows how it goes. Only the person who owns the policy can set it.
- With an owner who has no design training, leave out the method's words. Ask "Which of these may never be true, not even for a second?"

| Ask | What the answer decides |
| --- | --- |
| Could you buy this? | Whether there's anything to model |
| Which rules would do real harm if they broke, and who owns each one? | The first candidates for invariants (rules that hold at every save), and who settles them |
| When two of you say "enrolled", what does each of you do next? | Different actions need two words. The same action needs one word, even when the definitions differ |
| May this rule be broken for a moment? For how long, and who would notice? | Never: it goes inside one aggregate. For a while: an event, an agreed delay, and somebody who notices |
| How often do the rules change, who explains them, and how much of their time do we get? | Rules that rarely change, or nobody with time: stay with scripts. Rules that change often, and somebody who explains them: a model can pay |
| Do the words differ between products or regions, or only the rules? | Only the rules: one context, and a name for each variation. A table of values that the owner keeps is enough when the variations are few and stable. The words too: a context of its own |
| How long will it live, and how many teams will work on it? | More years and more teams make the contexts and the map pay more |

## What it costs

- The costs come first, and they're certain: the owner's time, the talks, the translation code, and a vocabulary that everybody who joins has to learn.
- The gain comes later, and it depends on the talks: a changed rule lands in one place.
- The first release takes longer than with scripts.
- Whole aggregates get loaded and saved, so screens need read models (views that are built only for reading).
- Rules that catch up later have to be explained to the people who see the delay.
- Every context adds a border to translate across. Every published event adds a format to keep.
- Scripts cost less at first. When the rules multiply, each script repeats some of them, and keeping the copies the same becomes the main cost.

## How it shapes the parts

**Where the effort goes: subdomains**

| Kind | How to recognize it | What it gets |
| --- | --- | --- |
| Core domain | It's why this system gets built. Its rules belong to this owner, and they interact | A careful model, and the best attention |
| Supporting subdomain | Needed, and specific to this owner, but the rules are few | The simplest thing that works. One rule that may never break can still get a small aggregate |
| Generic subdomain | Everybody needs it and solves it in much the same way | Buy it or keep it thin, and keep its words out of the core |

- "Core" means core for this project. A part isn't core because it's hard to build.
- The kind decides the modeling effort. It doesn't decide how careful to be. The simplest part can hold the most private data.
- Look at the kinds again when the business changes.

**Where a word keeps its meaning: bounded contexts**

A bounded context is an area where one model applies and each word has one meaning. Its words are its ubiquitous language: the owner, the design and the code all use them, and the glossary writes them down. Look for a border where:
- the same word starts to mean something else, or another group uses other words for the same thing
- somebody else owns the rules
- the rules change at another pace
- an event ends one phase of the work and starts another
- one side has to be right at once, and the other may follow later
- an outside system brings its own model

Check each border with the merge test. Imagine that one team builds both sides as one model. If the separate words would still be needed, the border is real. If the difference would disappear, remove the border.

- Make a context as large as one consistent vocabulary, and as small as one team can keep consistent. With one small team and one core, three or four are typical.
- A context isn't a service, a database, a team or a screen. Several contexts can run in one program (a modular monolith). A screen over two contexts is a user interface, and not a third context.
- Each context owns its data. One database with a schema for each context is enough.
- Give each context only the data that it needs. What never gets in can't leak out.

**How contexts meet: the context map**

Upstream is the side whose changes force the other side to adapt. It's about influence, and not about the direction of the data. Influence on a format gives no say over a business rule. When a carrier renames a status, you adapt the translation. What counts as "delivered" to your customers stays the owner's rule.

| Ask | Relationship |
| --- | --- |
| Is the connection not worth its cost? | Separate ways: no connection |
| You can't get the other side to change. Is its model good enough for you? | Conformist: take its model as it is |
| You can't get the other side to change. Would its model bend yours, or do several outside systems say the same thing in different words? | Anticorruption layer: translate on your side, into your own words. It can be thin |
| Do several parties need the same access to this context? | Open host service: one set of operations for everybody, usually with a published language (a documented format with versions) |
| Can neither side deliver without the other? | Partnership: plan and release together |
| Does the upstream side plan around the other side's needs? | Customer/supplier: the customer's tests run in the supplier's build |
| Is a small piece really the same and stable on both sides? | Shared kernel: share it on purpose, keep it tiny, and change it only together. Types of identifiers are typical |
| Is the other side a tangle that you can't fix? | Big ball of mud: draw a line around it, translate at the line, and don't model inside |

With one team the relationships still count. They say who has to agree before an interface changes.

**What has to be saved together: aggregates**

An invariant is a rule that has to be true at every save. An aggregate is the group of things that an invariant ties together. It changes as one unit, through one object: the root.

- Write each invariant as a forbidden combination: facts that may never be saved together. Some rules forbid a sequence instead: a student who left can't be marked present.
- Look for independent limits. Two rules that each limit another resource say nothing about each other. A design that checks only one of them breaks the other.
- Put in the aggregate exactly what its invariant has to see at the moment of the change.
- Compare several candidates, from one object to everything. Say for each one what it protects, what it misses and what it costs. Small means that it loads fast and collides rarely, and still sees everything that the rule is about.
- Before you make a boundary bigger, look for a missing word. A new concept can settle the rule at another moment, and the aggregate stays small.
- The boundary holds only if the save enforces it. Name the mechanism. The common one is a version number (optimistic concurrency): a save on an old version is refused.
- When something moves from one aggregate to another, both change. Ask the owner whether both places may be held for a moment. If so, take the new one first, and then release the old one. If not, one transaction for both is a recorded exception.

**What follows later: domain events**

- A rule that may catch up doesn't belong in the aggregate. The aggregate records an event in the past tense, such as "Student enrolled", and something reacts to it. This is eventual consistency.
- Write down for each reaction the delay that the owner accepts, and who notices when it takes longer.
- An event that leaves its context is a promise to others. It gets a documented format, a version, and only the fields that others need.

## Rules

The coding version has rules 1 to 10 in the same words, so that you and the developer can argue about them by number.

1. **The people who know the work shape the model, and their corrections change it.** A guess passes the demonstration and fails on a busy day. Your draft of a word or a rule stays a candidate until its owner settles it. Two agents who agree haven't settled anything.
2. **Every model has a named context, and inside it each word has one meaning.** People act on a word, so two meanings send somebody the wrong way. Don't force one vocabulary on every context either. That ends in endless arguments or in a vague compromise.
3. **The code uses the glossary's words, in the names of modules, classes, methods, events and tests.** The owner can only correct what they recognize. So give the developer every word that the part needs, and the words to avoid.
4. **Contexts meet only at the links on the context map. No context uses another one's internals or tables.** A table that others read becomes an interface that nobody agreed to. Write for each link who adapts, who translates and what crosses.
5. **The domain model is kept apart from screens, storage and outside systems.** A rule that lives in one screen is skipped by the next way in. Write the rule for the part, and never for a screen. What holds for one task only, such as who may do it, in which order and until when, can stand in its use case (rule 2 of `cache/dependencies/clean.md`).
6. **The modeling effort goes to the core. Supporting parts stay simple, and generic parts are bought or kept thin.** There's never time to model everything well. Effort spread evenly is taken from the part that matters most.
7. **An aggregate changes only through its root, and its invariants hold at every save.** One writer that goes around the root is enough to break the rule. List every writer in the design, with imports and one-off scripts.
8. **An aggregate points to another aggregate by its identity, and never holds the object.** A held object lets one save change two aggregates without anybody noticing.
9. **A rule that spans aggregates catches up within an agreed delay, unless the design records an exception.** With everything in one save, aggregates get huge and changes collide. An exception can be right: there's no way to send messages, one transaction is required, a query would be too slow, or a screen gets much simpler. Record it with its reason.
10. **The model and the code change together. A changed invariant, border, published event or meaning is agreed in the design before the code changes.** Otherwise the rule changes and nobody decided it. Ordinary work keeps every promise and needs no agreement: a bug fix that restores a rule, an index, or a sharper name for the same meaning that only one context uses.

When the owner asks for the method by name, or the project is `locked` on it, all ten hold. These may vary without leaving the method: objects or functions, layers or ports and adapters, one program or several services, how things are stored, how the talks are run, how many of the patterns a part uses, and whether there are factories or domain services at all. So a `locked` project can still have plain scripts in its supporting parts.

## Steps

You come back to these as you learn. The order is for the first time through.

1. Settle "buy or build".
2. Write the domain vision statement in a few sentences: what the core does, and why it's worth building. Leave out what every such system has. Later, ask of each request whether it serves the vision.
3. Walk through one whole flow with the owner, as events in the past tense: "Student enrolled", "Seat released". A search is a question, and not an event. "Row inserted" is technical, and not an event either. Mark every disagreement (a hotspot) as an open question with an owner. Mark the events that end a phase of the work (pivotal events), because borders often fall there.
   - Many roles and a broad flow: EventStorming, where everybody builds the timeline together.
   - One case and one or two experts: domain storytelling, which is who does what with which thing, in numbered sentences.
   - A plain interview works too.
4. Write the glossary. Say whole sentences in the new words, and let the owner correct them. "When a student leaves, the first person on the waitlist gets the seat." "No, the first one who can come at that hour." A sentence that sounds wrong is a hole in the model.
5. Sort the parts into core, supporting and generic.
6. Draw the contexts, and check each border with the merge test.
7. Draw the map as it is today. Draw the map that you want as a second one. A wished-for arrow on the first map gets mistaken for a connection that exists.
8. Test every translation there and back. Translate an outside fact into your word, and then back. If two outside facts that need different actions become one word inside, the translation lost something. A payment provider's "authorized" and "captured" can't both become "paid", because only one of them means that the money was collected.
9. Write the rules as forbidden combinations. Ask about each one whether it may be broken for a moment.
10. Compare the candidates for each aggregate, and pick one with the owner's answers beside you.
11. Name the events, what reacts to each one, the delay and who notices.
12. Write examples on both sides of every limit. That's where rules from different contexts turn out to clash.
13. Let a developer try the core model in code early, and let what they find change it. Pass on the owner's sentences and examples, and not only the rules. A model that's just handed over loses what the talks taught.

When there's code already, and several things are wrong at once, put the work in this order:
1. Stop the harm that's happening now. That's an incident (`team/incident_loop.md`), and it takes the smallest change: take a private field out of a message, or add a version check or a constraint. Don't wait for the redesign.
2. Draw the map as it is, and agree the words. It's cheap, and you can't split a model before people agree on what its words mean.
3. Give each rule one place and a test, and send every way in through it.
4. Stop the spread: put a translation around each outside model.
5. Change the structure last, one context at a time.

## What to write in the design

| What | Where |
| --- | --- |
| The vision, what's out of scope, the kind of each part, the contexts with the data that each one owns and who settles its words, the current map | HLD |
| A context's glossary, with a version | A document of its own, next to the HLD. The developer and the design engineer work with it too |
| A context's aggregates and life cycles, its events with their delays, its published formats, the examples | The SDD of that part, or the HLD when there is none |
| What must stay true: the invariants, which changes are allowed in which state, what may cross the border, the agreed delays | The design entry, in the glossary's words. No classes and no tables. Its line "Details" says where the glossary, the map and the SDD are, because the developer builds from them |
| Each decision, with what was rejected and what would reopen it. Each open question, with its owner | Beside the part that it's about |

A glossary line needs a near miss and somebody who decides. Without them it's only a dictionary:

| Word | Meaning here | Example | Not the same as | Avoid | Who decides |
| --- | --- | --- | --- | --- | --- |
| Enrolled | Holds a seat in a group | Ana has a seat on Monday at 7 | Paid, which is a word of Billing | "Registered", "active" | The school's manager |

A line for each link on the map:

| Upstream | Downstream | Relationship | What crosses | Why |
| --- | --- | --- | --- | --- |
| Payment provider | Billing | Anticorruption layer | The state of a payment, and nothing about the card | Its states would shape our refund rules |

- An aggregate: "Group, one for each weekly hour. Root: the group. Every save keeps: no more seats held than the room has. A save on an old version is refused. Writers: the website, the office, the nightly room import."
- A decision: "One group protects its seats. Rejected: one student's week, because it can't see the seats. Reopen it if saves collide often."
- A changed meaning: "From March 1, 'left' no longer counts students who changed groups. Older numbers keep the old meaning."

## What to look for in a plan

- Is every new name in the glossary? Would the owner recognize it?
- Which root does each write go through? Count imports, jobs, admin screens and one-off scripts.
- What makes the second of two competing saves fail? "It checks first" is no answer.
- Does the plan check every independent limit, or only the first one?
- How many aggregates does each save change? More than one needs an exception that the design records.
- What crosses a border that didn't cross it before? Is there private data in an event or a message?
- What happens when an event comes twice, or late?
- Is there a test for each rule, and one for each invariant where two saves race?
- Does the plan change an invariant, a border, a published event or a meaning? Then it comes back to you and the owner first.
- Are there ports, factories or aggregates in a part without hard rules? That's too much. Send it back.

Reopen the design, and don't defend it, when the developer shows one of these:
- a forbidden combination that the aggregate can't see
- saves that collide often
- two cases that need different actions and share one word
- rules that turned out simple enough for a script and a constraint, with the race between two saves tested

## Watch for

- **The patterns without the talks.** The code has folders called "entities" and "repositories", and no owner has seen the glossary. It's one of the most common ways that this goes wrong.
- **Everything is core.** Then nothing is.
- **A context for every table, or contexts named after technology.** The sign: one feature changes five contexts.
- **A service for every context, decided early.** Every later change to the model becomes a change across services. Learn the borders inside one program first.
- **A shared database that's called a shared kernel.** Everybody reads the tables, and nobody agreed to them.
- **Arrows without a direction of influence.** If a reader can't say which side has to adapt, the map says nothing.
- **An outside company that's called a partner.** Check whether it would change anything for you. If it wouldn't, conform or translate.
- **Every rule treated as immediate.** You get aggregates that collide. The reverse is worse: a rule that may never break is left to an event.
- **A policy settled by whoever writes the document.** The words and the rules have owners. Ask them.

## Example

An evening school lets students enroll on its website and at the office.

- **Words.** The office said "enrolled" for a student who holds a seat. Accounting meant that the student paid. The teacher meant that the student shows up. Each one leads to another action, so there are three words: enrolled, paid, attending.
- **Parts.** Enrollment is the core. Billing is supporting, and it translates the states of a bought payment service. Student Records is supporting, with plain scripts. "Front Office" was dropped as a context. It had no words of its own: it's a screen over Enrollment and Student Records.
- **Rules, with the owner's answers.**

| Never together | For a moment? | So |
| --- | --- | --- |
| More seats held in a group than the room has | "Never. There's no chair" | An invariant |
| One student with seats in two groups at the same hour | "An hour is fine, if they get a message" | It catches up. The office sees which ones are still open |
| An enrollment without an invoice | "By the end of the day" | It catches up. Accounting sees which ones are missing |

- **Candidates for the boundary.**

| Candidate | Protects | Misses, or costs |
| --- | --- | --- |
| One enrollment | Its own state | It can't see the other seats. Two people get the last one |
| One group with its seats | The seats | The student's other groups |
| One student's week | The student's hours | The seats |
| The whole term | Both | On opening day, every enrollment collides with every other one |
| One enrollment, and a database constraint on numbered seats | The seats | The rule sits in the schema. Tests need a database, and its errors need a translation |

- **Decision.** One group with its seats. The seats are the rule that may never break, and the hours may catch up.
- **A missing word instead of a bigger boundary.** Later the owner says that two groups at the same hour may never happen either. The whole term isn't the answer yet. Ask how the school plans its hours. "Students pick a track, and the groups in a track never meet at the same hour." The missing word was "track". Now the planning settles the hours, and the group stays small.
- **A clash that an example found.** Two rules were agreed: leaving is free until 7 days before the start, and the final hours are announced 5 days before the start. The example "a student leaves because of the announced hours" showed that such a student would always pay. The owner moved the announcement to 10 days.

## Done when

- The owner has corrected the glossary in whole sentences, and no word has two meanings in one context.
- Every part is core, supporting or generic, and gets effort to match.
- The current map shows every connection that exists, with who adapts and what crosses.
- Every rule that may never break names its aggregate, its writers and what makes a competing save fail.
- Every other rule has a delay, and somebody who notices.
- Every limit has an example on each side.
- Every decision says what was rejected and what would reopen it. Every open question has an owner.

## Then open

- `cache/domain/which_one_fits_modelling_a_crud_application.md`: you're not sure that the part needs this much.
- `cache/dependencies/hexagonal.md`: the core needs ports between its model and the technology.
- `cache/deployment/which_one_fits_modular_monolith_or_microservices.md`: somebody wants a service for each context.
- `cache/contracts/contract_first.md`: two contexts have to agree on an interface before either side is built.
- `cache/contracts/event_driven.md`: other contexts react to events on their own.
- `cache/storage/cqrs.md`: screens need views that the aggregates can't give cheaply.
- `cache/people/behavior_driven.md`: the examples need more work with the owner.
- `cache/describing/decision_records.md`: a boundary was hard to choose, and the reasons have to last.
- `subjects/changing_what_exists.md`: there's code already.
