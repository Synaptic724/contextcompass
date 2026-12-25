# Architecture description: design version

Purpose
- Describe a design so that each reader finds the answer to their own question, can trust it, and can check it.

Use it when
- Different readers need different answers about one system, and they can't get them by asking the people who made it.
- The owner names ISO/IEC/IEEE 42010 or arc42, or asks for "proper architecture documentation".
- One picture gets read in several ways, or two parts of the design contradict each other.
- A question matters, such as who may see an address, and no standard diagram answers it.
- A rule that is costly or illegal to break is spread over several parts.

## Don't use it when

- One small group uses, pays for and builds the system, sees it the same way, and has no regulator and no outside readers. The plain way is enough: a context diagram and a container diagram, each with a title, a key and labeled arrows, and a short list of decisions beside them.
- The code will be thrown away.
- Nobody will keep it current. It drifts as soon as the upkeep stops. Write less, and keep that little true.
- Someone wants it as proof that the system works. It only states what is intended. The proof is in tests, in checks that read the code, and in watching the system run.

The two ways combine. C4 diagrams can be most of the views. What you add is the list of questions, the legends, and the checks between the views.

## Ask first

| Ask the owner | What the answer decides |
| --- | --- |
| Who uses it, pays for it, builds it, runs it, supplies it or regulates it? Who is affected and never touches it? | The list of stakeholders. If it is one small group, take the plain way |
| What does each of them need to be able to find out? | The concerns. Each answer becomes a question on the list |
| What would hurt most if it went wrong? | Which view comes first, and which scenario you play through |
| Who would want to misuse it, and what are they after? | A concern that an attacker creates. The people who would be harmed hold it, not the attacker |
| What is inside, and what is outside? | The boundary. If the phone desk is inside too, other questions matter |
| When two of these pull against each other, who decides? | The name beside each conflict, such as cost against uptime |
| What will probably change next? | When you can stop writing |
| Does a contract or a regulator ask for conformance to the standard by name? | Whether a formal claim is worth its cost. If nobody asks, make none |
| Who will keep it true? | How much you can afford to write |

## What it costs

| | The plain way: diagrams and decisions | A full description |
| --- | --- | --- |
| To write | Quick | A slower start: people, questions, viewpoints, checks |
| To keep | Redraw when the structure changes | Every structural change also updates the views, and someone keeps them |
| A reader with a question | Guesses which diagram answers it | Goes from the question to the view |
| A part gets renamed | Two diagrams can disagree, and nobody notices | A check finds it, often a script |
| A question that no standard diagram answers | Has no place | Gets a viewpoint of its own |
| How it fails | Nobody knows why a diagram exists | More time goes into sorting information than into deciding |

- It doesn't make the system itself faster or safer. It changes how reliably the team keeps what was promised.
- Nobody has measured whether it pays. When you recommend it, say that this is your judgment.

## How it shapes the parts

- Each part gets one name, one responsibility, a list of operations that others may call, the data that it alone writes, and the parts that it may call. A call that isn't drawn isn't allowed.
- One promise often needs two answers. The static one says who may do it, such as "only Orders writes orders". The dynamic one says what happens when two requests arrive together. Neither is enough alone.
- To place a new rule, read the responsibilities, not the code. A rule that is checked where a fact is set doesn't have to be checked again wherever the fact is used. That holds as long as one part alone sets it.
- Hold each runtime scenario against the deployment view. When two copies of the application run, nothing in one copy's memory can stop a race between them. The decision has to sit in something that both share, such as the database.
- Always draw the top level. Open a part one level deeper only when it is important, complex, risky, surprising or often changed.
- The deeper level fits the level above when all four of these hold:
  1. Every call into the part arrives at its interface.
  2. Every call from an inner part to another part is one that the level above allows.
  3. Every call out of the part that the level above shows is made by some inner part.
  4. The inner parts together write exactly the data that the part owns.
- Checking the views finds holes in the design before there is code. A part that writes protected data and has no allowed call to the access log is a real hole, not a drawing mistake.

## Rules

**The people and their questions**

1. **Name the thing and its boundary first.** Say what is inside, and which people, outside systems, laws and limits surround it. The boundary decides which questions the description has to answer.
2. **Write every concern as a question that a view can answer.** "Security" is a topic, and nobody can check a topic. "Who can see an address, and is every look logged?" can be answered and checked. Give each question a short name, and use that name everywhere.
3. **Every stakeholder holds at least one concern, or comes off the list.** Keep the ones who never log in, such as a regulator or a supplier, because they can stop the project. Keep the people who build and run it. Their main question is "Where does a change belong?"
4. **An AI agent is a reader, not a stakeholder.** It has no claim of its own. Write what it needs as a concern of whoever builds and runs the system.
5. **Leave an open question open, in writing.** A concern can exist before anyone has agreed on the answer. Write down who will settle it. Don't fill in an answer because the view looks empty without one.
6. **Never settle a conflict in silence.** If the design picks low cost over uptime, the owner has to know that something was picked. Write down who decided, and what they accepted.
7. **Say where a concern is handled when no view answers it.** Some belong in the screen design or in the test plan. Say so, instead of pretending that a view covers them.

**The views**

8. **Every view says which concerns it answers, which version it belongs to, and what its boxes, arrows, rows and steps mean.** Without that, readers guess whether an arrow means "calls", "depends on" or "sends data to". One legend can serve several diagrams, if each of them names it.
9. **A diagram that answers nobody's question goes.** It costs upkeep and helps nobody to decide anything.
10. **Borrow a viewpoint before you make one.** Make your own only when a concern matters and no borrowed one frames it. Each new one is something more for readers to learn.
11. **One thing has one name: in every view, in the glossary and in the code.** No check between the views works without it. When many views name the same parts, define each part once and generate the views from that. A new name then changes everywhere.
12. **Say which time the description covers, and keep proposals out of it until they are accepted.** After that, they stand in the HLD, which says where the whole is going, and the design docs say what is built. A reader who trusts a proposal looks for a part that doesn't exist, or builds it although nobody decided to.

**The truth of it**

13. **A view states an intention. It is never proof that the system behaves that way.** Beside each important claim, name the test or the check that shows it, or write "not shown yet".
14. **When the code and the design disagree, first decide which one is wrong.** If the code left an accepted intention, the code gets fixed. If the intention has to change, it changes by a decision, and the code follows. Never rewrite the intention to make finished code look right.
15. **Never claim conformance because the headings are filled in.** A claim has to meet every requirement that the standard sets for a description, with none left out. It takes a licensed copy, a check of each requirement, and the evidence for each one. It is worth that when someone outside relies on it, such as a contract or an assessor. Using the standard's words is not a claim.

## Steps

1. Name the thing, its boundary and what surrounds it. Write down what the description is for, and which time it covers.
2. List everyone who uses, pays for, builds, runs, supplies or regulates it, and everyone it affects.
3. Ask each of them what they need to know. Write the answers as questions. Merge the duplicates, and note who shares each one.
4. Test the list with two words from the standard. The *aspect* is the side of the system that a concern is about: function, structure or information. If none is about information, you have probably missed the data. The *perspective* is where someone looks from, such as daily operations or compliance. If all of them look from the building side, you have only talked to yourselves.
5. Look for conflicts, and for someone who would misuse the system. Write down who decides each conflict, and who settles each open question.
6. Pick a viewpoint for each concern: a borrowed one where it fits, your own where none does.
7. Fill in the smallest view that answers the question. Start with the promise that would hurt most if it broke.
8. Write beside each concern which view answers it.
9. Check the views against each other. Sort each finding with the table below.
10. Write down the decisions. Link each one to the concerns it settles and the views it shows up in.
11. Stop when the likely decisions are supported. For each concern, ask which change is likely, and whether a reader could judge it from the views. If so, stop. If not, add the smallest view that would let them.

A good size for one small system with one sharp concern: short lists of people and concerns, four borrowed viewpoints and one of your own, about seven views of a page or less, a handful of decisions, and the cheap checks as a script. It has no view of the classes, no deeper level for every part, and no scenario for ordinary flows.

| Finding | What it means | Repair |
| --- | --- | --- |
| **Inconsistency** | Two statements can't both be true for the same version and environment | Decide which one is intended. Fix the other view, and the code too if it follows the wrong one |
| **Omission** | A view is silent about a case that its concern needs | Extend the view, or write down why the case doesn't matter |
| **Unverified claim** | The views agree, but nothing shows that the system does it | Ask for the test. The description needs no change |

The third one is the easiest to miss. A description can agree with itself completely and still be wrong about the system.

To weigh two designs, write a short description of each against the same concerns. The owner can then compare them question by question.

Open the description again when:
- a new stakeholder or a new concern turns up
- a decision changes
- a check between the views fails
- the code disagrees with it
- something went wrong, and nobody had decided what should happen then

Then go through all of it: stakeholders, concerns, viewpoints, views, checks, decisions. Write "unchanged" where that is so. Nothing is left for a reviewer to find out later.

## What to write in the design

When the owner names 42010, these have to be there: the thing and its surroundings, stakeholders with their concerns, a viewpoint for every view, a legend for every diagram and table, a name for every element, and decisions with their reasons. The notation, the format, the tools, the number of views and the depth are free. Markdown and text diagrams are fine.

| What | What it holds | Where |
| --- | --- | --- |
| First page | See below | HLD |
| Stakeholders | The role or organization, and its interest in the system | HLD |
| Concerns | Short name, the question, who holds it, who settles it, what answers it | HLD |
| Viewpoints | The conventions for one kind of view. A borrowed one takes one line: where it comes from, the concerns it frames, its kinds of diagram or table, the legend. Your own takes a full specification | HLD |
| Views | The answers for this one system. One viewpoint can govern several views, such as one deployment view for each environment | HLD. The inside of one part goes in its SDD, or in the HLD when there is none |
| Correspondences | Named relationships between the views. For each one: its kind (such as consistency, refinement, traceability or satisfaction), what it relates, and how it is checked | HLD, as an appendix |
| Decisions | Context, decision, status and consequences, with the links below | HLD |
| What must stay true in one part | Its responsibility, what it alone writes, what it may call, the promises it carries | Its design entry. The line "Details" says where the inside of the part is described, because the developer builds from it |

**The first page**
- Title, version and status.
- What is described (the entity of interest), and what surrounds it (its environment): people, outside systems, hosting, laws, hours, budget.
- What the description is for: who has to be able to judge what. This is not the purpose of the system. It decides what you may leave out.
- Which time it covers, such as "the design accepted for release 2". Proposals are kept elsewhere.
- Who keeps it, and who confirms what.
- Which conventions it follows, such as arc42's sections and C4's names. Say so in the design entries too. The project manager copies it to the design ticket, and that opens the versions of the other roles.
- Which descriptions it relates to, such as a supplier's interface.

**The views to choose from**

| Viewpoint | The question it answers | What to draw | Conventions that people drop |
| --- | --- | --- | --- |
| Context | What crosses the boundary, with whom, and what never does? | One box for the system, and one table row for each exchange with an outside system | Arrows run from whoever starts the exchange. The column "what never crosses" is never blank |
| Building block | Which part owns each rule, and what may depend on what? | A graph of allowed calls, and one row for each part: responsibility, operations, data it owns | A call that isn't drawn isn't allowed. A call to an outside system goes through the part's adapter |
| Runtime | What happens, in which order, when two things meet or something fails? | One numbered sequence for each scenario | Steps with the same number happen at the same time. Take a few: races, failures outside, operations. Leave out ordinary flows that carry no promise |
| Deployment | What runs where, what fails together, and what does it cost? | One diagram for each environment that matters, with short operating notes | Say how many copies of each thing run |
| Your own | The question that nothing else answers | Usually a table | Specify it first, as below |

**A viewpoint of your own**
1. Its name, the concerns it frames, and who reads its views.
2. Each kind of table or diagram (the model kind): what one row is, what each column may hold, and what a blank means. For protected data, "who may see it" lists roles and never names, "only writer" names exactly one part, and a blank means "not decided yet" and makes the view incomplete.
3. How to build a view: where to start, and whom to ask.
4. How to use a view: which row answers which question, and what a change has to do to the table before it is allowed.
5. The checks that tie it to the other views.

**The links for each decision**
- The concerns it settles. When a concern changes, reopen these decisions first.
- The views it shows up in. When a view changes, its decisions say whether the change is allowed.
- The evidence that it works.

**Checks between the views, to choose from**

| Check | How |
| --- | --- |
| Every concern is answered by a view, or listed as handled elsewhere | Script |
| A view answers only concerns that its viewpoint frames | Script |
| Every part in a runtime view is in the building block view | Script. Check people, outside systems and machines by reading |
| The only writer of a protected item owns its table | Script |
| Every part that writes protected data is allowed to call the access log | Script |
| Every store that a view names is in the deployment view | Reading |
| The deeper level fits the level above | Reading, with the four conditions |
| Each quality goal is met by the view that it points to | Reading, with its test |
| Our side of an interface matches the supplier's | Reading, at each release of theirs. When they differ, the repair is on your side, or in a talk with them |

Ask a developer for the script. It sees only the rules that someone wrote down and the names that someone kept as data. It can't tell whether a table lists every protected item.

**If the owner wants arc42**

arc42 gives you the shelves. Its headings don't ask for everything that a reader needs, so add the last column.

| Section | What goes in | What to add |
| --- | --- | --- |
| 1. Introduction and goals | The need, the top quality goals, stakeholders and concerns | The first page above, and a subsection for the viewpoints |
| 2. Constraints | Limits from outside | Who holds each one |
| 3. Context and scope | The context view: what is exchanged, and over which channel | The choice of boundary, in words |
| 4. Solution strategy | The key ideas, in short | A link from each idea to its decision |
| 5. Building block view | The top level, and deeper levels only where they matter | Concerns and legend, and the check between levels |
| 6. Runtime view | A few scenarios | The concern that each one answers |
| 7. Deployment view | One for each environment | Concerns and legend |
| 8. Crosscutting concepts | What several parts share, written once | A full viewpoint, if a concern depends on the concept |
| 9. Architecture decisions | The important, costly, large-scale or risky ones | The links above |
| 10. Quality requirements | A scenario for each quality goal | The view and the decision that meet it |
| 11. Risks and technical debt | Known risks in order of priority, with measures | Who accepted each one |
| 12. Glossary | The words of the domain and of the design | Your word beside the standard one |
| An appendix of your own | | The checks between the views |

- A view of your own goes in section 8 when it cuts across the parts. When it stands apart from them, it gets a section after 7.
- An empty section with a one-line reason is better than a page of filler. For something lighter than twelve sections, arc42 has a canvas of one page.
- One concern shows up in many sections. Don't look for a section for each concern. The column "what answers it" holds them together.

**A second, shorter description** is fine for one reader, such as a regulator who only asks how addresses are handled. It describes the same architecture, with the same names.

## What to look for in a plan

First find the views that the plan touches: every view that names a changed part, table, role, machine or outside system. That list is a start. A view on it may need no change, and a change can raise a question that no view answers yet.

Then look for a plan that:
- adds a call between two parts that isn't drawn, or writes data that another part owns
- adds a way in from outside, or sends something out that is on the "never crosses" list
- adds a reader or a writer of protected data. The table needs its row first, and the owner has to confirm it
- keeps a rule in one process's memory, while the deployment view shows two copies
- changes the order of steps, or what happens in one transaction, in a scenario that carries a promise
- gives a new name to something that has one
- relies on a test environment that can't show the problem. With one copy in test, a race between two copies never happens there. Ask for a test that sends two requests at once over two connections to the same database
- raises a case that no view covers. That is an omission in your design, not a mistake in the plan. Answer it in the view

## Watch for

| Sign | What is wrong | What to do |
| --- | --- | --- |
| A part in a view that nobody has decided on | A proposal described as if it were accepted | Move it into a proposed design change |
| "The app uses a lock", and two copies run | A contradiction that makes a broken promise look kept | Decide where the rule lives, then make every view say so |
| "App", "DB" and "SMS" as the same kind of box | One picture mixes parts, machines and other companies | Split it into views, each with its own question |
| Lines without a direction or a label | No legend | Say what each line means, and which way it runs |
| "Stakeholders: users, staff, developers" | People with different questions are lumped together, and the outsiders are missing | Split them until each has its own questions |
| "Two parcels in one locker is impossible" | The description is taken as evidence | Name the test, or write "not shown yet" |
| Twelve full sections, most of them routine | Everything is described and nothing is decided | Cut what changes no decision |
| A list of tools under "decisions" | The few that matter are buried | Keep the important, costly, large-scale or risky ones |
| "The system shall be secure", with no scenario | A goal that nobody can check | Write the scenario, and link it to a view |
| Nobody quotes the description in a review | It is decoration | Find the question it answers, or delete it |
| "Conforms to 42010" above a filled-in arc42 | A claim without evidence | Take the claim out |

The first two do the most damage, because a reader who trusts them acts on something that isn't true.

An older document may use older words. "System of interest" is now "entity of interest", and "architecture model" is now "view component". Match the words before you compare it with yours.

## Example

A parcel service runs lockers at stations. A courier puts a parcel in, and the customer opens the locker with a code.

| Concern | Question | Held by | Settled by | Answered by |
| --- | --- | --- | --- | --- |
| One locker, one parcel | Can two couriers ever be given the same locker? | Couriers, customers | The owner | Building block view: only Lockers writes assignments. Runtime view: two couriers, one locker. Shown by the test with two connections |
| Who waits for what | Who can see an address, and can a stranger find out that someone expects a parcel? | Customers, the owner, the regulator. Against them: a thief | The owner | Address view, under a viewpoint of its own |
| Codes arrive | What happens to pickup codes when the message provider is down? | Customers, the owner | The owner, still open | Nothing yet |
| A readable screen | Can a courier read the station's screen in the sun? | Couriers | The designer | No view. Handled in the screen design and a field test |

```text
Runtime view: two couriers want the last free locker. Design version 1.2.
Answers: One locker, one parcel.
Legend: numbered steps in time order. "A -> B: x" means that A asks B to do x.
Steps with the same number happen at the same time.

1. Courier 1 -> Application, copy 1 -> Lockers: assign(parcel 81)
1. Courier 2 -> Application, copy 2 -> Lockers: assign(parcel 94)
2. Lockers, in each copy -> Database: save the assignment
3. Database: allows one open assignment for each locker. It keeps one and refuses the other
4. Lockers -> Courier 1: "locker 12"
4. Lockers -> Courier 2: "station full", with the nearest station that has room
```

The address viewpoint, in short:
- It frames "Who waits for what". The owner reads its views, the regulator on request, and every developer whose change touches an address.
- The address table has one row for each protected item: where it is stored, which roles may see it, the only part that writes it, and the part that logs each look.
- The list of ways in has one row for each page, link and callback that a stranger can reach: what the caller has to present, and whether the answer differs for known and unknown customers. An answer that differs gives something away.

What the checks found:
- The first draft said that Lockers holds a lock in memory. The deployment view shows two copies. That was an inconsistency. The rule moved into the database, and both views say so now.
- The address table names Notices as the only writer of pickup codes. The building block view didn't let Notices call Access log. That was a hole in the design, found before there was code.
- Nothing answers "Codes arrive". It stays on the list as open, with the owner's name beside it.

## Done when

- Every stakeholder holds a concern. Every concern is a question with a short name, a holder, and someone who settles it.
- Every concern points to the view that answers it or the place that handles it, or is marked as open.
- Every view names its concerns, its version and its legend.
- Every part has the same name everywhere.
- Every check between the views holds, or its break is written down with a name beside it.
- Every important claim names its evidence, or says "not shown yet".
- A reader can judge the changes that are likely from the views alone.
- The owner has confirmed the concerns and every decision that trades one concern against another.

## Then open

- `cache/describing/which_one_fits_describing_an_architecture.md`: before you choose between C4, arc42 and a full description
- `cache/describing/c4.md`: to draw the context, container and component views
- `cache/describing/structural_and_behavioral_views.md`: when you need more views of structure or behavior to choose from
- `cache/judging/quality_scenarios.md`: to turn a quality concern into something that can be checked
- `cache/describing/decision_records.md`: to write the decisions behind the views
- `cache/describing/design_models_and_patches.md`: when the design has to change, or the code has left it
- `cache/judging/conformance.md`: to check that the code follows the views
- `cache/judging/atam.md`: to judge the described design against ranked scenarios
