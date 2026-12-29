# Architecture description: docs version

Purpose
- Write down what the code does in the same terms as the design's views, so that the two can be laid side by side.

Use it when
- The design is written as views that answer named concerns, and you update the context docs or compare them with it.
- You write a patch for a change to a part, a call, a table, a way in or an outside system that a view names.
- Two documents disagree, or use two names for one thing.
- Someone asks whether the code still follows a view.

The words come from ISO/IEC/IEEE 42010. A **concern** is a question that matters to someone. A **view** answers it for this system. A **legend** says what the boxes, arrows, rows and steps mean. A **correspondence** is a named relationship that can be checked, between two views or between a view and something else.

## What to write down

**In the context docs: the code's side of each view**

| View in the design, with its section in arc42 | What you write about the code | Where |
| --- | --- | --- |
| Context (3): what crosses the boundary | Each outside system that the code really talks to: who starts the exchange, what data crosses, over which channel. Each way in from outside, and what a caller has to present | `src_architecture` |
| Building block (5): the parts and their allowed calls | The parts that exist. For each one: what it does, the operations that others call, the tables it writes, the parts it calls | `src_components`, with the whole graph in `src_architecture` |
| Runtime (6): scenarios that carry a promise | The real order of the steps, what happens in one transaction, and what the code does when something fails | `src_architecture` |
| Deployment (7): what runs where | What runs in each environment, and how many copies | `src_architecture` |
| A view of the design's own, such as who may see an address (often in 8) | For each protected item: where it is stored, which code reads it, which code writes it, which code logs the look | `src_components` |
| The evidence beside a claim, such as a quality goal (10) | The test or the check that shows it, or "not shown yet" | `tests_architecture`, `tests_components` |

Write these down too:
- The commit that the text describes.
- A legend for each diagram and table, or the name of the legend that it reuses.
- What the code has and no view names, such as a part, a table or a scheduled job.
- Where the test environment differs from production. With one copy in test and two in production, a race between copies never shows up in test.

**In a patch: everything that the change touches**
1. List the changed things of every kind: parts, tables, roles, machines, outside systems.
2. Look up every view, and every entry in the context docs, that names one of them.
3. For each one, write the new text, or write "no change". Leave nothing for a reader to find out later.
4. Treat the list as a start. A view on it may need no change, and a change can raise a question that no view answers yet. Tell the architect about those.
5. If the new text would contradict a view, stop. The design has to change first, and that takes a decision.

**An entry, as an example**

```text
src_components, at commit 4f2c1a9

Lockers
- Does: gives a free locker to a parcel, and frees it after pickup.
- Others call: assign, release, free lockers at a station.
- Writes: locker_assignments. Searched all the code for other writers: none.
- Calls: Stations (reads locker sizes), Access log (records each look at an address).
- Shown by: test_two_couriers_one_locker, with two connections to one database.
- Not shown yet: that a locker is freed after 72 hours.
- Differs from design 1.2: calls Notices. The building block view doesn't draw that call.
  Raised in a pushback.

src_architecture, calls between the parts, at commit 4f2c1a9
Legend: "A -> B: x" means that code in A calls B to do x. Every call that was found is listed.
Read from imports. A call through a name in a string would not show up here.

Station pages -> Lockers: assign, release
Lockers -> Stations: read locker sizes
Lockers -> Access log: record a look at an address
Lockers -> Notices: send a pickup code        (not in design 1.2)
```

## In which words

- **Use the design's name for each part.** One thing has one name: in every view, in the glossary and in the code. When the code uses another name, write both once, and report it.
- **Say what each arrow means and which way it runs:** "calls", "reads", "writes", "sends". A bare line can mean three things.
- **Write what the code does at this commit.** "Will" belongs in the patch. "Is meant to" belongs in the design.
- **Write "only" when nothing else can do it,** such as when the database refuses every other writer. After a search, write "no other writer found". Before one, write "Lockers writes it. Other writers not searched."
- **Never write "impossible", "guaranteed" or "secure".** Write what the test shows, and name the test.
- **A blank means "not known yet".** Say so in the legend, and don't fill a blank with a guess.
- **List roles, not people's names.**
- **Name a finding by its kind,** so that everyone knows which repair it needs:
  - *Convergence*: intended, and in the code.
  - *Divergence*: in the code, and not intended.
  - *Absence*: intended, and not in the code.
  - *Inconsistency*: two statements that can't both be true for the same version and environment.
  - *Omission*: a view that is silent about a case that its concern needs.
  - *Unverified claim*: everything agrees, and nothing shows that the system does it.

## How to compare it with the code

1. Write down the two things that you compare: the design version and the commit. A view without a version can't be compared with anything.
2. List the parts in the building block view. Assign each folder of code to one of them, and write down what belongs to none.
3. Pull the real calls between the parts out of the code. Sort them into convergences, divergences and absences.
4. Go through the other claims with the table below.
5. Compare the names: views, glossary, context docs, code.
6. Run the checks between the views, or read them through. Report what breaks to the architect. Don't repair a view yourself.
7. Report each real finding that the design entry doesn't name yet. When the design is right and the code breaks it, it's a defect: open a ticket. When the design doesn't fit, or nobody can say which side is right, ask whoever decides the design, and quote both sides. Give its kind, its place in the code, the sentence in the design, and who has to decide.

| The design claims | Look at |
| --- | --- |
| Only these parts call each other | The imports between the parts. Then raw SQL against another part's tables, and calls through a name in a string. An import check misses both |
| Only this part writes the table | Every write to that table, in all of the code |
| Every look is logged | Each path that reads the item. The call to the log has to be there |
| Only these roles may see it | The role settings of the running system |
| Two requests at once end with one result | What decides it, and whether all the running copies share that. Then the test that sends two at once |
| This many copies run | The deployment settings of that environment |
| This data never goes to that outside system | Each exchange with it, and the data that it carries |

**Checks between the views**

- Every concern is answered by a view, or listed as handled elsewhere.
- A view answers only concerns that its viewpoint frames. The viewpoint is the set of conventions that the view follows.
- Every part in a runtime view is in the building block view.
- The only writer of a protected item owns its table.
- Every part that writes protected data is allowed to call the access log.
- Every store that a view names is in the deployment view.
- The deeper level fits the level above.
- Our side of an interface matches the supplier's. Check it again at each release of theirs.

A short script can check the first five on every change, if the names are kept as data. Ask a developer to put it in the build. The other three take reading.

The deeper level fits the level above when all four of these hold. Check the same four for the code of a part that has a deeper level.
1. Every call into the part arrives at its interface.
2. Every call from an inner part to another part is one that the level above allows.
3. Every call out of the part that the level above shows is made by some inner part.
4. The inner parts together write exactly the data that the part owns.

## What a break looks like

| What you see | What it is | What happens next |
| --- | --- | --- |
| A call in the code that the view doesn't draw | A divergence: a shortcut in the code, or a view that is incomplete | When nobody can say which, the architect decides. Never add the arrow yourself |
| A drawn call that the code never makes | An absence. Harmless if the view only permits the call. A defect if a promise needs it, such as the call to the access log | If a promise needs it, the code gets fixed, not the design |
| A part or a service in a view that the code doesn't have | Work that isn't built yet, or a proposal described as if it were accepted | Look for its design patch. When there is none, ask the architect |
| Two views that can't both be true | An inconsistency. It can make a broken promise look kept | The architect decides which one is intended. Then the other view gets fixed, and the code too if it follows the wrong one |
| A failure or a race that no view mentions, though a concern needs it | An omission | The architect extends the view, or writes down why the case doesn't matter |
| Everything agrees, and no test shows it | An unverified claim | Ask for the test. The text stays as it is |
| Two names for one thing | Names that drift | The architect picks one. The documents and the code follow |

Signs that the whole description has gone stale:
- Its last change is far older than the code's.
- It names parts that the code doesn't have, or misses parts that it does have.
- Nobody quotes it in a review.
- Comparing it with the code turns up many divergences at once.

## Watch for

- **A view states an intention. It is never proof that the system behaves that way.** Keep the evidence apart, and link to it.
- **When the code and the design disagree, first find out which one is wrong.** When that isn't plain, somebody has to decide it, and that isn't you. If the code left an accepted intention, the code gets fixed. If the intention has to change, it changes by a decision, and the code follows. Never rewrite the intention to make finished code look right.
- An edit to the design in the same change as the code that it describes. That is how intent gets rewritten to fit the code. Ask who decided it.
- Agreement that proves nothing. Documents can agree with each other completely and still be wrong about the system.
- A script that passes. It sees only the rules that someone wrote down and the names that someone kept as data. It can't tell whether a table lists every protected item.
- An update that waits. Change the text together with the code, or write down why nothing needs to change.
- A view that no longer answers a live question. Tell the architect, so that it can go.
- "Conforms to ISO/IEC/IEEE 42010" on a document whose only evidence is filled-in headings. Report it. A claim has to meet every requirement that the standard sets for a description, with none left out.

## Done when

- Every part, table, way in and outside system in the code is in the context docs, under the design's name for it.
- Every diagram and table has a legend, and the commit that it describes.
- Every "only" and "never" says what it rests on, and every important claim names its test or says "not shown yet".
- Every view that the change touches has new text or "no change" in the patch.
- Every disagreement has a kind, a place, and someone who decides it. You have changed nothing in the design.

## Then open

- `cache/describing/design_models_and_patches.md`: to work out what a disagreement means, and to write the finding
- `cache/judging/conformance.md`: to say what a check on every change has to see, and to record it
- `cache/describing/c4.md`: when the views are C4 diagrams
- `cache/describing/structural_and_behavioral_views.md`: when the design uses other views of structure or behavior
- `subjects/compare_code_with_a_design.md`: for a quick pass over one part
