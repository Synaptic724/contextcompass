# Parts and boundaries: design version

Purpose
- Cut the system so that an expected change stays in one part, and every rule has one home.

Use it when
- You are drawing the parts: what each one does, which data it owns, and which others it may use.
- A plan crosses a boundary: it uses a part that isn't on the list, touches another part's data, or decides a rule in a second place.
- One small change keeps reaching several parts.

Don't use it when
- There are a few simple operations, one store, and one team that can follow all of it. Write one procedure for each operation. Where two writes at once could break a rule, let the storage refuse one. Draw parts when kinds of work start to change for different reasons.
- The question is whether something should ship, scale or fail on its own.

Ask first

| Ask the owner | What the answer decides |
| --- | --- |
| What happens on a normal day, and on a bad one? Who decides each result? | The candidates for parts |
| What must always be true, whoever does the work? | The rules that each need one home |
| If the first half works and the second half is refused, is a promise broken? | Yes: one operation, all or nothing. No: the second half may follow later, if somebody can see that it's waiting |
| What do you expect to change? Which outside service might be replaced? Which rule do people argue about? | What the parts should hide |
| These two rules look alike. If one changes, must the other change at that moment? | Yes: one rule. No: two rules |
| What has to happen every time, such as a log entry when somebody opens private data? | Which uses are required, not only allowed |

What it costs
- Each boundary is an interface to read, keep and check. It pays when several parts would otherwise know a decision that is likely to change. It pays nothing when only one place knows it anyway.
- Several calls in a row between parts can slow a screen. Offer one read made for it, with the same access checks and log entries.
- Parts in one program still share its crashes, database and access rights. A boundary in the code protects none of those.

How it shapes the parts

| If you cut by | What goes wrong |
| --- | --- |
| Kind of code: screens, rules, storage | Every new feature touches every part |
| Steps of the work | Every step knows the data that is passed along, so a new format changes them all |
| Table | A rule between two tables has no home |
| Channel: web, phone, counter | Each channel decides the same rule for itself |
| Place or customer group | Nobody can keep a rule that spans two of them |

- Cut by work that gives somebody a result (a business capability), such as "price a parcel". Keep its rules and data with it.
- Let each part hide how it works: how it stores data, which service it calls, how it picks between candidates (information hiding).
- Don't hide a promise to people. The part offers it, and it changes only by agreement. A rule can be both promised and hidden: the owner approves the order of a waiting list, and one part computes it.
- Offer operations in the caller's words, with every answer that can come back. "Reserve space for a parcel" is an operation. "Update the van row" hands the rule to the caller.
- Choose the inside of a part separately. Group it by request (vertical slices) when most changes are whole features. Group it by kind of code (layers) when most changes hit storage or a rule that many requests share.

Rules
1. **Every rule and its data belong to one part.** Only that part decides the rule and writes the data. Another part may keep a copy to read, if the design says how old it may be and who may see it.
2. **Use another part only through its public way in,** never through its tables or its inner code. A report may read a view that the part offers for it.
3. **A part uses only the parts on its list.** The list is in the design. A use that isn't on it is a change to the design.
4. **No circles between parts.** To break one, pass a value if that is all the other part needs, put the sequence in an operation above both, or merge two parts that make one decision.
5. **What must be true at the same moment happens in one commit.** Never build it from two operations that each commit. Two parts with one database may share a commit: one operation leads, and each part makes its own write. In a part that is domain-driven or hexagonal, this is an exception, and the design records it. An effect that may come later, or that goes to an outside service, is recorded in the commit and carried out afterward.
6. **Keep frameworks, the database and outside services out of the rules.** A short operation with few rules and one stable store may call the database itself.
7. **Share a rule only when it is one rule:** the same meaning, decided by one person, changed at the same moment, and a promise breaks if only one copy changes. Otherwise keep two, even when they look alike.

Steps
1. Follow the real work and its exceptions. Include nightly jobs, imports, reports and scripts. Write down each result and who decides it.
2. List what must always be true, and the data that each rule needs.
3. List the choices about how the work gets done. Say why each one might change, and how soon.
4. Group what changes for the same reason, and what must be true at the same moment. Give every rule and every choice to one group.
5. Compare that cut with its strongest rival, usually two close parts merged. Merge them when both always change together and most operations need both. Also merge a part that has no rules of its own into its neighbor.
6. List who may use whom, and look for circles. Look at events too: two parts can keep setting each other off.
7. Walk each expected change through the parts. If it reaches more than one, the cut is wrong or a promise is changing. Redraw for the first. Take the second to the owner.

What to write in the design
- In the HLD: a table with each part's work, its rules and data, what it hides and what it may use. Mark the required uses. Add what must be true at the same moment, the rival cut and why it lost, and what would reopen the question.
- In each design entry: what only this part decides and writes, what it promises, how it says no, which parts it may use and must use, and whether a use through another part counts. No files or classes.
- In a drawing: what an arrow means, such as "may use" or "calls while it runs", and whether a missing arrow means forbidden.
- For each rule: how a break will be seen. Folders and names enforce nothing, and an import check sees only imports. "Only this part writes" needs a search for writers, or database permissions. "At the same moment" needs a test that fails halfway, and a test with two writers at once.
- The look-alikes that you kept apart on purpose, so that nobody merges them.

What to look for in a plan
- Every new file and table names its part. Jobs, imports, reports and scripts use the same public way in as the screens.
- No part hands out a live row, an object that still needs the database, or a dictionary with column names as keys. The caller would depend on the table without any import.
- What must be true at the same moment is one commit. "Take it off one van, then put it on the next" is two, and another parcel can take the space in between.
- Shared code is technical only. A rule that several parts need still belongs to one part.
- The plan names the check that fails when the boundary is crossed, and what that check can't see.
- When a plan crosses a boundary, find the reason first:

| Reason | Answer |
| --- | --- |
| It was the shortest way | Use the public way in |
| The public way in can't do it | Add an operation there, in the caller's words |
| Both parts need the same rule | Give the rule to one of them, or merge the two |
| One part translates the other's inner codes | The interface leaks. Return the meaning, and keep the codes inside |

Watch for
- Two rules that share a number. "Free storage for 3 days" and "complaints within 3 days" change for different reasons.
- One box for the whole program. Say separately what runs together, ships together and commits together, and who owns which data.

Example
- A parcel service, cut by work:

| Part | Only it decides | Hides | May use |
| --- | --- | --- | --- |
| Pricing | What a parcel costs | Weight classes, the rate table | Nothing |
| Loading | Which van takes a parcel. A van never goes over its limit | How loads are stored and added up | Nothing |
| Notices | When a customer gets a text | The text service | Loading |
| Claims | What is paid for a lost parcel | How a claim is checked | Pricing, Loading |

- At the same moment: the parcel is on the van, and the van's load has gone up. That is one operation of Loading. The text may come later.
- A new weight class changes only Pricing. A new text service changes only Notices.
- Insured parcels change Pricing and Claims. That is a new promise to customers, so it goes to the owner.

Done when
- Every rule, and all data that gets written, has one part next to it.
- Each expected change reaches one part, or changes a promise that the owner knows about.
- The list of uses has no circles, and marks the required ones.
- Whoever builds can tell from the design where a new rule goes.

Then open
- `subjects/contracts_between_parts.md`, to write what each part offers.
- `subjects/rules_that_must_never_break.md`, for a rule that two requests at once could break.
- `cache/principles/information_hiding.md`, when it's unclear what a part should hide.
- `cache/deployment/modular_monolith.md`, when the parts ship as one program.
- `cache/deployment/which_one_fits_modular_monolith_or_microservices.md`, when a part may have to ship on its own.
- `cache/code/which_one_fits_vertical_slices_or_layers.md`, for the inside of a part.
- `cache/dependencies/which_one_fits_dependencies_inside_an_application.md`, for how far to keep storage and services from the rules.
