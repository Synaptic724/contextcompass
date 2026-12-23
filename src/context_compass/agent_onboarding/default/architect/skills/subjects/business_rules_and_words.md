# Business rules and the owner's words: design version

Purpose
- Find the rules and words that the software has to get right, and give each rule the smallest home that keeps it true.

Use it when
- The owner explains how the work really goes, and you hear a rule, an exception, or a word that people use in two ways.
- You decide where a rule lives: in a procedure, a function, an object, or a model of the business.
- Someone wants domain-driven design, or plain tables, before anyone has named a rule.

Don't use it when
- The part only keeps records. A change touches one record, the checks are few, and each word has one meaning. A short story with examples and a plain form are enough.
- The owner can buy a product that already handles the rules. Then design only the connection to it.

Ask first

| Ask the owner | What the answer points to |
| --- | --- |
| Walk me through the last ordinary case, and then the last exception. What else had to change? | One record and a steady check: the plain way. Rules that affect each other and come back in other actions: one shared home |
| When you use this word, what do you do next? And your colleague? | The same thing: one word. Something else: two words |
| What must never be true together, not even for a moment? What may catch up, and how late? | The first kind holds at every save. The second kind follows after the save |
| Who decides this rule, and who only works with it? | Only the one who decides can settle a question about it |
| What else changes these facts: an import, a nightly job, a script? | Each one goes through the rule's home |
| Two people want the last one. Who gets it, and what do we owe the other? | Seeing it on a screen holds nothing. If it should, the hold is a rule of its own, with an end |
| What counts for a deadline: when the request comes in, or when it's handled? | When it comes in: keep that time, and use it again for a retry. When it's handled: take a new time for each try |
| Which rule changes next? Can you give me an example? | One action changes: stay small. Several would change together: one home now |

- Ask what happened, not how it works. Let people finish before you ask what should have happened. Keep your own answer out of the question.

What it costs
- The plain way costs little until a second procedure copies a rule. Then the copies drift apart, and each change means finding all of them.
- A model of the business (a domain model) costs the owner's time, a word list to keep current, and translation to and from the tables. You pay first, and gain later, when the rules change. If nobody has time to explain the rules, keep the design simple.

How it shapes the parts
- A rule's home is the one place that decides it.

| What you found | The home |
| --- | --- |
| A record with a steady meaning and a few checks of its own | A transaction script: one procedure for each operation. Or an active record: an object that wraps one row |
| One hard rule that the storage can enforce against every writer | The same procedure with a guarded save, which is refused when the rule would break. A critical rule can still be a small one |
| One decision with many cases or several callers, or one that you have to explain later | A pure function: it gets facts, returns an answer, and changes nothing |
| One lasting thing that many actions change, and its state decides what may happen next | An object that owns those changes, with pure functions for the calculations |
| Rules that affect each other and keep changing, words that differ between groups, and someone who can explain them | A domain model, for that part only |
| The same words everywhere, and only some values differ by product or region | A table of values that the owner keeps |
| A problem that every business has, such as sending messages | Buy it, and translate its words at the edge |

- Where a word changes its meaning, there may be a boundary between two parts (two bounded contexts). Other signs are another person who decides, another pace of change, and an outside system with its own words. To test it, picture both sides as one part. If both sets of words are still needed, the boundary is real. If not, leave it out.

Rules
1. One word has one meaning inside a part. When two meanings lead to different actions, use two words. When they always lead to the same action, one word is enough.
2. Use the owner's words as names in the design, the code and the tests. An outside system's words stop at the edge, unless they fit here as they are.
3. Each rule has one home, and every save goes through it, even one from an import, a job or a script. Two checks are one rule only when they answer the same question from the same facts.
4. When a rule must hold at every save (an invariant), save its facts as one piece. Let nothing change them between the check and the save.
5. When a rule may catch up (eventual consistency), say how late, and who notices when it's later.
6. When a decision has several cases, or has to be explained later, hand it its facts, including the time. When the next fact depends on an earlier answer, make two decisions. When several conditions decide together, give each combination exactly one result (a decision table).
7. Give a refusal its own name when it leads to a different next step. When two refusals can apply, the order of the checks is part of the rule.
8. Take the smallest home that keeps the rule. Move to a bigger one when a question about meaning has no single place for its answer, not because the code got long.

Steps

While you look at what exists:

1. Collect the last cases and the last exceptions. Write down who said what.
2. List the words, and split each one that has two meanings. Say the new words to the owner in whole sentences, and let them correct you.
3. Write each rule as something forbidden: facts that are never saved together, or a step that never follows another.
4. Keep limits on different things apart. "Within the budget" and "within the stock" are two rules, and keeping one says nothing about the other. When member, weekend and age decide a price together, list the values of each. Two, two and three make twelve cases. Take the ones that nobody thought of to the owner.

When you work out the shape:

5. Before you enlarge an aggregate, the group of things that's saved as one, look for a missing word. A "reservation" may settle the clash earlier.
6. Give each rule its home. Compare it with the plain way, and give the plain way the same guard, permissions and recovery.

What to write in the design
- HLD, or a document next to it: a word list (glossary) for each part. Each word has its meaning, an example, a near miss, words to avoid, and the person who settles a dispute.
- HLD or SDD: each rule in the owner's words. Add who decides it, "at every save" or how late, what changes its facts, what a person hears when the answer is no, and what then stays as it was.
- The home of each rule, and what would change that choice. Where the plain way is enough, say so.
- Design entry: only what must stay true, in these words, such as "a voucher pays for one order at most". Add the agreed delays, and where the word list is.
- The start date of a new meaning. Old records and figures keep the old one. The code and the tests change together with the word.
- Open questions about meaning, each with the person who answers it. A guess written as a rule is hard to find later.

What to look for in a plan
- A check and then a save, with nothing that ties them together. Two requests can both pass the check.
- A guard that covers one limit and misses another. Compare what the rule reads with what the save checks.
- A writer that's not on the list, such as an import, a repair script or an admin page.
- The same rule again in a screen or a handler.
- A decision that reads the clock or a setting by itself.
- Names that the owner wouldn't recognize, or a status number that needs a comment.
- A rule without a test in the owner's words.
- More structure than the rule needs, such as an object model for an address book.

Watch for
- One flag for several facts. "Sent", "arrived" and "answered" lead to different actions. Translate an outside word in and back out. If two facts became one, something got lost.
- An unfair contest. A model with a guarded save always beats forms that each write on their own. Set it against one guarded procedure.
- A rule that may catch up, held at every save. The aggregate grows until unrelated saves block each other. The other way round, the forbidden thing gets saved.
- A difficult part taken for an important one. Put the effort into the part that makes the software worth building (the core domain). Privacy and safety still hold in every part.
- A developer who needs two words where the design has one. Ask the owner what people do next in each case.

Example
- A shop gives out vouchers. The website calls one "used" when the code is typed in, and the bookkeeper when the order is paid. After a failed payment, the website refuses the code, and the bookkeeper would accept it. The design gets two words: "held" and "used".
- The rule: a voucher pays for one order at most. The owner decides it, and it holds at every save. The website, the desk and a nightly import all change vouchers.
- The home: one function decides, and one procedure saves with a guard. A model would add nothing here. The customer's address, in the same release, gets a plain form.

Done when
- The owner heard each word and each rule in a whole sentence, and agreed.
- Each rule has one person who decides it, one home, and "at every save" or a longest delay.
- Everything that changes its facts is on the list.
- The design says where the plain way is enough.

Then open
- `subjects/parts_and_boundaries.md`, when a word changes its meaning.
- `subjects/rules_that_must_never_break.md`, when a rule must hold at every save.
- `cache/domain/which_one_fits_structuring_business_logic.md`, when you can't decide on a rule's home.
- `cache/domain/which_one_fits_modelling_a_crud_application.md`, when most of the software is forms over records.
- `cache/data/structured_analysis.md`, for a large decision table.
- `cache/domain/domain_driven.md`, when you choose a domain model, or the owner asks for one.
- `cache/people/use_case_driven.md`, when people disagree on what a good ending is, or a reply can get lost.
