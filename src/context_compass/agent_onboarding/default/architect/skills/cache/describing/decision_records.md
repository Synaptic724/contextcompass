# Decision records: design version

Purpose
- Keep the reason for every choice that matters, so that nobody later obeys it or undoes it blindly.

Use it when
- A choice needs the full form: several options are credible, people disagree, or it touches money, protected data or an outside contract. For a short record, `subjects/record_a_decision.md` is enough.
- A plan or a pushback goes against an earlier choice, and you have to know whether that choice still holds.
- Someone asks which rule applied to something that happened in the past.
- You're recovering a design, and the code is surprisingly strict or odd with nothing to explain it.
- The owner asks for ADRs (architecture decision records) or for MADR.

## Don't use it when

- The work will be thrown away. At most, record the decision to throw it away.
- The choice is hidden inside one part, and one agent can undo it in an afternoon. A code comment that says why is enough, however odd the choice looks.
- It's a product rule, such as "a quote is valid for 14 days". That belongs with the needs, and the owner decides it. A record holds the structure that answers the rule, and cites it. Some rules are both, such as "we never store card numbers". Then the rule goes with the needs, and the record says how the system keeps it, and why.
- It's a supplier or a package that sits behind one part's own interface. Record the rule that puts it there. The choice itself needs a record only when it leaks into other parts, or when a law leaves just one supplier.
- It's a coding standard. That belongs in the style guide.
- Nobody opens the log before changing the system. First fix where it lives and how people reach it.
- The system is small or short-lived, the same few people look after it, choices are cheap to undo, and the tests are strong. Then the code, the tests and the change history carry enough.

## Ask first

**1. Does it deserve a record?** It has to touch the structure, a quality, a boundary or an outside party. If it does, one yes is enough:
- Do others build on it, so that changing it breaks what they assume?
- Would undoing it take coordinated work, such as changes in several parts, a data migration or a new contract with a supplier?
- Does it decide how well a quality goal is met, where a boundary runs, or which part is responsible for what?
- Does it look odd or wrong without its reasons, so that someone will undo it blindly? Unless you can say no with confidence, write a short record.

The size of the code change is a poor guide. One line can change a rule that every part relies on.

These decisions are easy to miss:
- what the system will not do, and ideas that were turned down
- a default that came with a framework, when a quality goal depends on it
- a choice made in a hurry, during an incident
- a decision to wait, when others could think that the matter was settled: "We haven't decided how returns by mail work. Until we do, no code for them is merged."
- a shortcut that someone let through with "fine for now"

**2. How much does it have to say?** Take the lightest form that lets a later reader understand the decision and check it.

| What's true | Form |
| --- | --- |
| One option is clearly right once the forces are written down | Short (the Nygard form): title, context, decision, status, consequences |
| A proposal is turned down, or a small choice is settled quickly | MADR with only its required sections: the problem, the options, the outcome |
| Two or more options are credible, people disagree, someone has to build a check, or it touches money, protected data or an outside contract | Full MADR: also the drivers, the good and bad points of each option, and the confirmation |
| A law or an auditor will ask about it, or many requirements hang on it | An audit form (Tyree-Akerman): also the assumptions, constraints and implications, and the requirements and principles behind it |

**3. Who accepts it?** The owner decides what is promised, and you decide how it's built. So the owner accepts a record about what the system is for, what people were promised, or anything they agreed to in the HLD or an SDD. You draft it, list the options and check the facts, and set it to accepted only when the owner has said yes. A choice that stays inside what they agreed to is yours to accept, and the record says that you did. Either way, a record stops applying only when a new one takes over.

**4. What does it cover, and from when?** Ask this whenever a rule starts later than it was agreed, or covers only some cases.

**5. What would make it wrong?** The answer becomes the last consequence: "Revisit if ...".

## What it costs

- A short record is cheap. A full one takes several times as long to write and to review.
- Statuses, links and notes have to stay current. A stale log is worse than none, because people believe it.
- A record guards nothing by itself. Only a check or a constraint stops a break.
- Many people read a log for years, so a private detail in it leaks.
- If a record becomes a permit that has to be signed before any work starts, people stop writing them, and decisions move back into chat.

It pays when the next one who needs the reason is far away from the one who had it. One of these is enough, so don't count them: choices that are expensive to undo, rules that cross parts, a system that outlives its first team, a law or an auditor that asks why, or agents that start each conversation without a memory of the last one.

## How it shapes the parts

- **The design says what holds now. The log says why, who decided and when.** The HLD and the SDDs state the current design and cite the records in force. The log also keeps what was replaced, turned down or only proposed. With a log alone, readers have to replay the history to learn what holds today. With a design alone, the reasons are gone.
- **Every record names the parts that it governs,** the rejected and proposed ones too. Then anyone who is about to change a part can list everything that was decided about it.
- **Boundaries and ownership get records, not only technology.** "Only Stock changes stock levels" feels like a detail. It keeps a rule true everywhere, and it's the first thing that someone in a hurry will undo.
- **The log lives where the agents that change the system will find it.** That is `system_docs/design/decisions/`: one file for each record, with a plain number such as 7, and an `INDEX.md`. It also works before there is an HLD. Files next to the code are reviewed and versioned with it. A wiki is easy to edit in place, so history gets lost. In an issue tracker, "closed" means that the work is done, not that the decision is in force. Send links to people who don't use the repository.
- **There is one log for the whole system,** even when the system has several repositories. A record then names the repository as well as the part.
- **The consequences of one record often become the context of the next.** When a decision turns out badly, look at the earlier ones that it rests on too.

## Rules

1. **One decision in each record.** If the decision says "and also", split it and link the two. Otherwise nobody can say which half still holds when the other half is replaced.
2. **Record what passes the test, the rejected ideas too.** A rejected record stops the same idea from coming back on the same evidence. Say in it what new evidence would reopen the question.
3. **Never rewrite an accepted decision.** A proposed one isn't history yet, so you can rewrite it freely. After it's accepted, only the left side of the table below may change.
4. **Never reuse a number, and never delete a record.** Old references would point at the wrong decision, or at nothing.
5. **Link a replacement both ways, with its scope.** If only the new record names the old one, someone who opens the old one follows a rule that no longer holds.
6. **Keep the status current.** A reader has to see whether the record governs today. "Proposed" is a broken promise once the code that depends on it has shipped.
7. **Describe the forces fairly, and list the costs too.** The context states facts and doesn't argue. Every decision makes something harder.
8. **Say who decided, and when.** Give the dates of acceptance, of effect and of writing when they differ. A decision made in a hurry gets its record as soon as possible, with the true time of both. Never backdate one.
9. **Keep one copy that counts.** Everything else links to it. A ticket can be that copy if it keeps the decision, its scope, who decided and its history where a later reader will find them.
10. **A confirmation is a plan until its check exists.** Mark each line "Built" or "Not yet built". For the second, add who builds it, by when, and what stands in until then.

| May change in an accepted record | May not change |
| --- | --- |
| The status, when a later decision replaces or retires it, and `date` with it | The decision |
| Links to other records | The context as it was at the time |
| A dated note at the end | The consequences as they were foreseen. If one turns out wrong, say so in a note |
| The date it took effect, if the record named an event for it | The acceptance date, and who decided |
| The mark on a confirmation line | What that line says will be checked |
| Typing errors and broken links | Anything else that changes the meaning |

## Steps

**Write one**
1. Say that a decision is needed, on the ticket or in the conversation where it came up.
2. Take the next free number, and open a record with the status `proposed`.
3. Write the context from facts, as if the decision were still open. Include what pulls against the likely answer.
4. Name the options, even in the short form. A sentence or two on the main alternative answers "did they think of ...?".
5. Write the decision in full sentences: "We will ...". Say who, what, where and when.
6. List every consequence: the good, the bad, and the rules that follow from it. Ask what it makes harder, slower or more expensive. End with "Revisit if ...".
7. Check every fact. A draft from an agent reads well whether it's true or not.
8. If the owner has to accept it, ask them: yes, no, or not yet. When the people who decide don't agree, keep both positions with their reasons and leave the record `proposed`. No code may depend on either answer until then.
9. Once it's accepted, fill in the dates, update the index, and in the same change update the HLD, or write what changes into a design patch. The code comes after that. If the code comes first, the record describes what was built, and the decision was never open.
10. See to it that the promised checks get built.

A rejected record changes nothing in the design, so it goes straight into the log.

**When something happens to an accepted decision**

| What happened | What to do |
| --- | --- |
| The decision itself changes | Write a new record that supersedes (replaces) the old one. The old one's status names the new one |
| A new decision takes over part of its scope | Write a new record that supersedes it in part. The old one stays accepted for the rest. Each names the other, with the part that moved and the date |
| Only the way it's carried out changes, or a later fact or a review has to be kept | Add a dated note |
| It's retired, and nothing takes its place | Set it to `deprecated`. It still explains what was done while it applied |
| A new decision leaves the old rule as it was | Change nothing. Opening a second warehouse doesn't replace "only Stock changes stock levels" |
| New evidence supports an idea that was rejected, or you want to go back to an older way | Write a new record that links to the old one. Don't reopen the old one |

**Find out which decision governed a case**
1. List the records whose scope covers the case, the replaced ones too.
2. Compare the time of the case with the time when each took effect, to the hour if that matters. Don't use the acceptance date, and don't just take the newest record.
3. Look for a partial replacement, and check whether the case falls into that part.
4. If two accepted records claim the same case and disagree, the owner settles it when it's about what was promised or agreed to, and you do when it's about how something is built. Neither the later date nor the higher number wins.

**Look again at a decision**
- When a "Revisit if" comes true, hold each force in the context against the new situation. If the decision still fits, add a dated note that says who looked and what they found. Without it, the next reader will wonder whether anyone checked. If it no longer fits, write a new record.
- With every change to the design, list the records whose "Revisit if" it touches.
- Read through the whole log at each new version of the design. Look for links that go only one way, old `proposed` records, checks that were never built, and consequences that nobody carried out. Triggers alone miss slow change, and a schedule alone turns into a ritual.

**Write down old decisions when you recover a design**
- Start with the ones that someone is most likely to undo blindly. Look for code that's strict on purpose, rules that cross parts, and things that are expensive to change.
- Tell a decision from a mistake. Somebody chose a decision knowingly, often with a reason that they can still give. Ask them. Then accept it in a record, or reject it in one and have the code corrected.
- Say that the record was written afterward, and when. Don't invent a date for the decision.
- Say where each reason comes from. Call a guess a guess. Write "not known" when it isn't known.
- Ask the owner to accept it as what they want now. That's a new decision, with today's date.

**When a secret or a personal detail got into a record**
1. Replace the text with "[removed]". Keep the record, its number and the rest of it.
2. Add a dated note: what kind of thing was removed, why, and who asked for it. Don't repeat it.
3. Have a leaked password or key revoked. Taking out the text doesn't make it secret again.
4. Rewrite the version history only when the law requires it, and note that too.

## What to write in the design

**The fields.** They go at the top of the file, between two `---` lines, so that a script can read them. The first three rows are MADR's own. The others are additions, and they're what lets someone find the rule that applied to an old case.

| Field | What it holds | On which records |
| --- | --- | --- |
| `status` | `proposed`, `accepted`, `rejected`, `deprecated`, or "superseded by" and a number | All |
| `date` | When the decision was last updated. It moves with the status, so it can't tell you when the decision was made. A link or a note doesn't move it | All |
| `decision-makers`, `consulted`, `informed` | Who decided, who was asked, who was told | The first on all, the others when there is someone to name |
| `accepted` | When it was accepted. It never moves | All that were ever accepted |
| `recorded` | When it was written, if that was after the decision | Only those |
| `effective-from` | When it starts to apply. If it waits for an event, name the event in the text, and fill in the field when it happens | All that apply or have applied |
| `applies-to` | The parts that it governs | All, the rejected and proposed ones too |
| `supersedes`, `supersedes-in-part` | Which record it replaces, and for which part | The new record |
| `superseded-in-part-by` | Which record took over, for which part, from when | The old record, which stays accepted |

Write dates as `2026-03-02`. When the hour matters, write the time in UTC, such as `2026-10-01T06:00Z`. Words like "after the release" go in the text, never in a date field.

**The text.**
- **Title:** the decision itself, so that the index reads as a list of decisions. Write "An order keeps the price it was placed at", not "Prices" or "Use snapshots".
- **Context:** the forces on both sides. Someone who disagrees with the decision should still call it fair.
- **Options,** when more than one was credible: each at its strongest, with at least one honest "Good, because".
- **Decision:** specific enough to answer a question about a piece of code with yes or no. "We will protect privacy" is a value, not a decision.
- **Consequences:** benefits, costs, rules for others, and "Revisit if ...".
- **In MADR, the outcome line:** `Chosen option: "...", because ...`. It names what settled the matter: the only option that meets a must, the one that answers a certain force, or the best one overall. Every driver goes back to something that was already agreed.
- **Confirmation:** what will be checked and how, one line for each check, with its mark.

**What to leave out:** details that will change, such as columns and settings. The whole debate, which you can link to. Secrets and personal data: name the kind of data, never a person. Keep a record to one or two pages.

**Where it has to show up.**
- **The file's name:** the number and the title, so that the folder reads as a list of decisions.
- **The index, `INDEX.md`:** number, decision, status, accepted, effective from, applies to. Update it in the same change as the record. It answers three questions: what was decided about this, does it hold now, and what held then? When it gets long, group it by part, and add a view of what's in force. Put a few plain sentences for the owner at the top.
- **The newest record of a long chain:** when a decision has been replaced several times, sum up the chain in a sentence or two.
- **The HLD and the SDD:** each section cites the accepted records behind it.
- **The design entry:** what must stay true, with the number of the record that says why.
- **The design ticket:** the records that govern the piece, the rejected and proposed ones too.
- **A list of evidence:** for each accepted record, what should be true in the code, which check shows it, and whether that check is built. Strengthen the weakest line first. The weakest checks depend on someone remembering to look.

Ask for a small check of the log in the build: known statuses, no gaps in the numbers, an acceptance date on everything that was accepted, and links that go both ways. It shows that the log agrees with itself, and nothing more.

## What to look for in a plan

- It names the records that govern every part it touches.
- It doesn't go against an accepted record in silence. If the developer has proof that the record is wrong, that's a pushback, and it needs a new proposed record before the code.
- It doesn't build on a proposed record. Otherwise the decision falls to whoever writes the code first.
- It doesn't bring back a rejected idea without the evidence that the record asks for.
- It doesn't hide a decision. If a choice in the plan passes the test in "Ask first" and has no record, get it decided now: accepted in a record, or rejected in one, with the plan corrected.
- It builds each promised check together with the code that the check guards.
- The check sees what the rule is about. A check of imports can't see who writes to a table.
- It follows the rules in the consequences, such as "every handler has to treat a repeat as harmless".
- The code that carries out a decision will name the record in its docstring, so that the next reader finds it.

## Watch for

- **An accepted decision that was edited to match the code.** This is the most harmful mistake, because nobody who wasn't there can see it. Restore the text. Then fix the code, or get a new decision.
- **Records about technology, and none about boundaries, ownership or trade-offs between qualities.** This is the most common gap.
- **The newest record taken for the rule in force.** It may not apply yet, or only to some cases.
- **A context that sells.** Look for "best practice", "modern" and "clean", with nothing that pulls the other way.
- **A decision that nobody can check,** such as "where appropriate".
- **An option with nothing good said about it.** Nobody ever considered it.
- **An agent that was told to record all decisions.** It will record test tools and names. Give it the test in "Ask first".
- **A shortcut that was let through.** Agents copy the code that they find, even when it goes against a record. Decide it soon, and have a check built.
- **A log that nobody keeps up.** Everything is accepted and nothing was ever rejected or replaced, in a system that has clearly changed. Or the newest record is years old, while the code changes every week.
- **A passing check taken as proof that the decision is right.** It only shows that the code follows it.

## Example

A shop writes a short record about something that looks like needless duplication:

```
---
status: accepted
date: 2026-03-02
decision-makers: the owner
consulted: the developer
accepted: 2026-03-02
effective-from: 2026-03-02
applies-to: orders, catalog, invoices
superseded-in-part-by: 15, for subscription orders, from 2026-10-01T06:00Z
---

7. An order keeps the price it was placed at

Context
The shop changes prices every week. Invoices, refunds and complaints need the price that the
customer agreed to, and Catalog holds only today's price. The owner wants an invoice to stay the
same after it was sent.
Against this, a copy in every order has to be stored. A price that was entered wrongly would be
easier to correct in one place. Catalog could also keep dated prices. Then every old invoice would
depend on Catalog.

Decision
We will copy the name, the price and the tax rate of each product into the order when it is placed.
After that, Orders and Invoices will not read Catalog for that order.

Consequences
- Invoices and refunds stay the same, whatever happens to the product later.
- A wrong price has to be corrected in every order that has it.
- Support staff see old product names on old orders.
- A new field on the invoice has to be copied into the order too.
- Revisit if Catalog starts to keep dated prices for another reason.
```

Without the record, someone will "clean up" the copy, and old invoices will change.

Later, record 15 says that a subscription takes the price of the day when it renews. It was accepted on 14 September and switched on at 06:00 UTC on 1 October. It carries `supersedes-in-part: 7, for subscription orders`. Which record governs?

| Case | Record | The trap |
| --- | --- | --- |
| A subscription that renewed on 20 September | 7 | Record 15 was accepted by then, but it didn't apply yet |
| A subscription that renewed on 1 October at 05:45 UTC | 7 | It's the right day, but before the hour |
| A subscription that renewed on 2 October | 15 | None |
| An ordinary order on 2 October | 7 | Record 15 is newer, but it covers only subscriptions |

**The fuller form.** A parcel service decides who may read the photos that drivers take. This is the middle part of a full MADR record. The good and bad points of each option come after it.

```
Decision Drivers
- Every view of a photo is logged (privacy goal in the HLD).
- Support sees a photo within three seconds (quality goal in the HLD).

Considered Options
- Each part reads the photo storage itself
- Only Proof reads the storage, and hands out every photo
- Public links that expire after an hour

Decision Outcome
Chosen option: "Only Proof reads the storage", because it is the only option in which every view
is logged.
- Good, because the rule is kept in one place.
- Bad, because support sees no photos while Proof is down.

Confirmation
- The build fails if another part uses the storage package. Built.
- A test views a photo and finds one log entry. Built.
- A nightly job compares the storage's own access list with our log. Not yet built. The developer
  builds it by 2026-05-15. Until then, every change to the storage rights gets a review.
```

**Weak lines, and better ones:**

| Weak | Why | Better |
| --- | --- | --- |
| Title: "Use a queue" | It names a tool, not what was decided | "Orders announces every change through an outbox" |
| "Queues are best practice, and they scale" | It argues, and names no force in this project | "The mail provider is sometimes down, and an order has to go through anyway" |
| "A queue will be used for events" | Nobody can check it: who writes, when, and what happens to a repeat? | "We will save each order and exactly one event about it in the same transaction" |
| "Reliable events, clean structure" | Only benefits | "An event can arrive twice, so every handler has to treat a repeat as harmless" |

## Done when

- Someone who disagrees would accept the context as fair.
- You can hold a piece of code against the decision and get a yes or a no.
- The consequences name at least one cost, and what would reopen the question.
- The status shows whether the record governs today, and from when.
- You can get from the record to the one that it replaced, and back.
- Whoever had to accept it did, and the record says who.
- The index, the design entry and the design ticket lead to it.
- Every line of the confirmation says whether its check exists.

## Then open

- `cache/describing/which_one_fits_recording_a_decision.md` when you haven't settled where decisions live, or how much they say.
- `subjects/record_a_decision.md` for a quick record in the middle of design work.
- `cache/describing/design_models_and_patches.md` when the decision changes the design.
- `cache/judging/quality_scenarios.md` when the drivers are still words like "fast" or "secure".
- `cache/judging/conformance.md` to choose a check that sees what the decision is about.
- `cache/judging/evolutionary_architecture.md` to turn a confirmation into a check that runs with every change.
