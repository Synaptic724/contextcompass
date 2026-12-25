# Architecture conformance: design version

Purpose
- Say what each part may use, must use and must never use, so exactly that everybody reads it the same way, and decide what a difference between the code and the design means.

Use it when
- Several hands change the code, and the design has rules about what the parts may do to each other.
- The diagram has arrows, and nobody can say whether a missing arrow is forbidden.
- A finding comes in, and you have to decide: fix the code, change the design, or wait.
- Somebody asks for an exception to a rule about structure.
- The design changes, and its rules and checks have to change with it.

## Don't use it when
- The design hasn't settled. The rules would change every day, and the check would teach everybody to ignore it. Compare anyway, but only report. Don't let it fail the build until the structure holds still.
- It is a prototype, a script or a system with a single part.
- One or two people or agents review every change together, and the rules protect nothing more than tidiness. A careful review of each change is the plain way, and it is enough.
- Nobody can own the rules, the check, and the map that says which code belongs to which part. A check without an owner decays into noise.
- You want to know whether the structure is good, or whether the system behaves correctly. This only shows whether the code follows the design.
- There is no design to follow yet. Then use the comparison to explore, as described under the steps, and let nothing fail.

It pays when several people or agents change code that will live for years, and a rule protects something real: a single writer for data that must never be wrong, or a law about who may see what.

Other ways to keep the code with the design:

| Way | Better at | Loses when |
| --- | --- | --- |
| A review of every change | Sees context and intent, and costs nothing extra if you review already | Changes arrive faster than anybody can read them. Indirect uses are easy to miss |
| A periodic review | Sees drift, behavior and names, which no check can | Breaks pile up between two reviews |
| Real walls: separate services, repositories or deployments | Hard to cross by accident | They cost a lot to run. The rules move into network contracts, which drift too |
| Private members in the language | Free, and always on | It can't say which public part may use which. In some languages it is only a convention |
| Nothing | Costs nothing for a tiny, steady team | Nobody sees the damage until it hurts |

The usual answer is both: automated checks on every change for the rules that can be stated exactly, and a review at every milestone for the rest.

## Ask first

A diagram leaves these questions open. Answer them in the design, once.

| Ask | What the answer decides |
| --- | --- |
| What does an arrow mean: an import, a call, a network request, a read of data? | What gets compared. Calls can be compared with calls. Calls compared with the file structure mean nothing |
| What does a missing arrow mean: forbidden, left out of the sketch, or not built yet? | Whether you have an allowlist, a sketch or a target. The same picture gives three different checks |
| Is this use allowed or required? | Whether its absence is a finding |
| If A uses B and B uses C, does A use C? | Whether the rule is about direct or indirect use. Tools differ, so say it |
| What does the rule protect, and what goes wrong without it? | Whether it deserves a check, and who may relax it |
| Where would a break show: in imports, in data writes, in what runs, or in behavior? | Which check can see it. An import check never sees a direct write to a table |
| Does the code break it already? | Whether you start with a list of known violations |

Don't ask the owner about imports. Ask what would hurt: "What if two people buy the last item?" "What do you have to be able to show about private data?" A rule that protects such a thing is theirs too. Relaxing it is their decision as much as yours.

## What it costs

| | You gain | You pay |
| --- | --- | --- |
| Maintainability | A change stays inside its part. A break is caught while it is one line, not a tangle | The rules are maintained with the design. A stale rule blocks good changes |
| Testability | Parts that meet only through interfaces can be tested through them | Behavior still needs its own tests |
| Performance | Nothing at run time | One more step in each build |
| Scalability | Clean boundaries keep a later split possible | Nothing directly |
| Security and compliance | Proof that only the right parts reach private data, and a record of each finding and decision | False safety, when nobody says what the check can't see |
| Cost | Mistakes are found before they become incidents | Setting up, owning and testing the checks, and deciding the findings |
| Team load | The build applies the same rule to everybody, and nobody has to police it | Red builds for changes that look harmless, and time for exceptions |
| Time to deliver | Less untangling later | Some changes wait for a design change |

The strongest point against it: it hardens yesterday's design. Under pressure, people learn to loosen the check instead of deciding. Where every red build is cleared that way, the check is worse than none.

## How it shapes the parts

- **Give each part a small public interface, and keep the rest private.** Then "only through the interface" can be checked. When an interface lacks an operation that a neighbor needs, people reach around it. The answer is a better interface, not a sterner rule.
- **Give each piece of data one writer.** The part that guards the rule about that data is the one that writes it. A second writer skips the guard, and the log entries and messages that go with it.
- **Arrange the allowed uses without a cycle.** Two parts that use each other can't change alone.
- **Wire everything together in one place.** If most links are chosen by configuration while the system runs, a check of the code sees little.
- **Keep business rules out of shared folders.** Every part may use such a folder, and it is usually left out of the comparison. A rule that lands there is open to all, and no check sees it.
- **Decide how strongly data ownership is enforced.** That choice shapes the design. Parts that run as separate processes can each have a database role, and the database refuses a stray write. Parts inside one process share one connection pool, and so one role. There the owning part needs its own pool and role. Without them, only a search for writes and a review stand behind the rule.

## Rules

The developer has these rules in the same words and under the same numbers. "Whoever owns the rule" is you for a rule about structure. When the rule protects something that people rely on, it is the owner too. Before a check is loosened, the owner always hears it in plain words: what would pass afterward that fails today. Nobody approves that for their own change.

1. **Write each rule in the design, with its reason, before a check enforces it.** A rule that lives only in a tool's settings has no owner and no reason. Nobody can argue about it, so somebody deletes it.
2. **Say for each use whether it is allowed, required or forbidden, and whether indirect use counts.** A missing allowed use is fine. A missing required one is a finding.
3. **Say what every result covers: the view, the revision, the extractor and the map. Record what it can't see, and what covers that instead.** The view is the kind of relation: imports, calls, data writes, running jobs. The extractor reads it from the code. The map says which code belongs to which part. "The imports of Orders follow the table at this revision" can be shown. "The system conforms" can't.
4. **Check the evidence before anything else. Until then a difference is a candidate, not a violation.** The cause may be a wrong name, a file in the wrong folder or a design that is out of date.
5. **Never edit the design to match the code, and never loosen a check to make it pass. Only whoever owns the rule decides that.** The first turns an accident into an approval that nobody gave. The second hides the finding without deciding it.
6. **Compare known violations by name, never by count. The list only shrinks.** It is a memory, not a permission. One fixed and one added leave the count the same.
7. **Make an exception narrow, named, approved and dated. It covers one use or one writer, and everything else still fails.** When the date comes, decide again: extend it, have it fixed, or change the design. The date fixes nothing. It forces the decision.
8. **Show each check a deliberate violation of every form that it claims to catch.** A check that has never failed has never been shown to work.
9. **Correct the map only for a reason that doesn't depend on the result. Never merge two parts to make a finding go away.** The code is still the same. A coarser model just can't ask the question anymore.
10. **Keep the file and line behind every arrow.** One arrow can stand for many uses. Without the lines nobody can judge it or fix it.
11. **When the design changes, change the rules, the map and the checks together with the code, after the design change is agreed.** Otherwise the build is red because the rules ran ahead of the code, or green because the code ran ahead of the rules.
12. **Once a rule is agreed, run its automated check on every change, and let a break fail the build. Give every check that needs a reader a trigger and a name.** While the design is still moving, report only.
13. **A passing check speaks for one view only. It says nothing about blurred structure, and nothing about behavior.** Erosion breaks a stated rule, so a check can find it. Drift breaks no rule and blurs the shape, until the rules are easy to break. Somebody has to read for drift.

## Steps

1. **Pick the rules that carry weight.** State those whose break would hurt. Leave out what is only decoration. The structure that you chose brings rules of its own, such as the order of the layers, dependencies that only point inward, or modules behind interfaces.
2. **Name the parts, and what each is responsible for.** Say what stays out of the comparison, such as technical helpers, and why. Every such choice hides something. Parts without a design entry have no rules yet. Name them too.
3. **Write the table of allowed uses.** Say that anything not listed is forbidden.
4. **Test each required use.** A use is required when a stated obligation depends on its effect: a law, a rule that must never break, a duty to log. Then every part that does what the obligation covers needs it, and no other part does. A part that gets private data only through another part's interface doesn't need its own log entry, if that other part logs each look.
5. **Check the table itself.** Each required use has to be allowed too. If cycles are forbidden, the allowed uses must not contain one.
6. **Plan the evidence for each rule.** Name the view, the check, what it misses, what covers that, when it runs, and who reads it. Without the "misses" column, the plan claims more than its checks can show.
7. **Settle what is broken already.** Deal first with anything that does harm. List the rest by name, and mark each one in its design entry as a known difference, so that the project manager can follow them. Let only new violations fail. Don't wait with the check until the code is clean, and don't leave out whole parts.
8. **Decide each finding.** The design engineer brings the evidence, the rule, the history and the harm. You choose one line of the table below.

| What it is | When | What happens |
| --- | --- | --- |
| Implementation defect | The design is current and right, and nobody chose to leave it | The code is fixed, and a check has to catch it next time |
| Design flaw | The design is current, but wrong or too strict to follow sensibly | You change the design, with the owner. The code is fixed too, if it broke something |
| Design out of date | The change was approved on record, and the design wasn't updated | You update the design and name the decision. The code stays |
| Unrecorded decision | Somebody left the design on purpose, without the authority or without a record | Decide it now and record it. Then the code is fixed or the design changes |
| Below the design's level | It touches nothing that the design promises | Nothing changes. The design engineer notes it |
| Evidence error | The check misread the code | The check is repaired and run again. The record says what went wrong |
| Hold | The evidence or the authority is missing, and nothing is harmed meanwhile | Both sides stay as they are. Name the open question, who answers it, and the date to look again |

- What was never built is open work, and no finding. It has no place in the design docs. Move the line back into a design patch, so that it goes into the plan.
- When nobody can find the history, the design counts as what was meant.
- One finding can be two of these. A developer takes a shortcut because the interface lacks an operation. That is a defect with a design flaw behind it. Repair both, or the shortcut comes back.
- Before you make a rule stricter, ask why it broke. If nobody knew it, write it where developers start. If no operation fits, widen the interface. If nobody owns the boundary, name somebody. If a release was due, an exception with a date was the honest way.

**When the code has no design yet, explore with the same comparison.** Sketch the parts that you expect, and the uses between them. Have the real uses extracted, and compare. A difference isn't a violation now. It teaches you something, so refine the sketch and compare again, several times. The result says what the code does. The owner says what was meant. Only then does it become rules.

## What to write in the design

**Allowed uses**, for a shop. Not listed means forbidden, and "use" means a direct reference in the code.

| Part | May use | Must use |
| --- | --- | --- |
| Orders | Stock, Customers, Access log | Access log |
| Returns | Orders, Stock | |
| Messages | Orders, Customers | |
| Customers | Access log | Access log |
| Stock | nothing | |
| Access log | nothing | |

Orders and Customers store addresses, and every look at an address is logged. So both must use the Access log. Messages gets addresses only through Customers, which logs them.

**Rules in the design entries**, as something that must stay true. These are the kinds:

| Kind | In a design entry | What shows a break |
| --- | --- | --- |
| Allowed uses | "Returns uses Orders and Stock, and nothing else" | Imports |
| Forbidden use | "Nothing uses the start-up code" | Imports |
| Layers | "Screens use rules, and rules never use screens" | Imports |
| Independence | "Stock and Customers know nothing of each other" | Imports |
| No cycles | "What Orders uses never uses Orders" | Imports |
| Public interface only | "Other parts use Stock's public operations, never its storage" | Imports |
| Required use | "Every look at an address leaves a log entry" | A missing import, and a test that the entry is really written |
| Data ownership | "Only Stock changes stock levels" | A search for writes, and the rights in the database |
| Content | "The shared folder holds technical helpers only" | Reading |

**The evidence plan:**

| Rule | View | Check | Misses | What covers that | When, and who |
| --- | --- | --- | --- | --- | --- |
| Allowed uses | Imports | Import check | Links that are made at run time | The list of entry points | Every change, in the build. The list at every release |
| Only Stock changes stock levels | Data writes | Search for write statements | Statements built from pieces, writes through a mapper, scripts | A database role of its own for Stock | Every change, in the build. The role at every write |
| Every look at an address leaves a log entry | Imports, then behavior | The comparison reports a missing required use. A test reads an address and looks for the entry | An import that nothing calls, paths that the test doesn't run | Each covers part of what the other misses | Every change, in the build |
| Nothing runs that the design doesn't know | The running system | The list of entry points against the scheduler's configuration | Scripts that somebody runs by hand | The review at the release | Every release, the design engineer |
| The shared folder holds technical helpers only | Content | Reading | What the reader overlooks | Every new file there is mapped to a part | Every change that adds one, the design engineer |
| The last item is sold once | Behavior | A test with two orders at the same moment | Timings that the test doesn't produce | A guard in the database | Every change. The guard at every write |

**Each exception:** the rule, the one use that is let through, the reason, who approved it, the date, how the build enforces it, and which change removes it. For example: the end-of-day report may read Stock's tables directly, and nothing else may. This ends when Stock offers a query for it, and by the end of the month at the latest. The change that adds the query deletes the entry.

The map names code, so it doesn't belong in a design entry. It stays beside the check. The design engineer records it in the context docs.

## What to look for in a plan
- **A use that isn't in the table, or a write to data that another part owns.** Ask which operation is missing.
- **A new scheduled job, script, handler or event subscription.** No import shows it. It has to go on the list of entry points.
- **A new file in a shared folder.** Ask what it holds.
- **A new part or a new outside provider.** The plan covers the allowed uses, the interface, the data, the map and the checks. Only one part uses the provider's client.
- **A change to a check, to the map or to the list of known violations.** There has to be an agreed decision behind it.
- **Two parts that merge soon after a finding between them.** The use is still in the code.
- **A feature that claims to fit the design.** Then no rule, no map and no check has to change, and the green checks show that it stayed inside its parts.
- **A required use that is proved only by an import.** An import can exist and never run. Ask for a test of the effect.
- **"The checks pass" as proof that it works.** The checks make the right path the only path. Only a test of the behavior shows that the path is right.

## Watch for

| Mistake | How you notice it |
| --- | --- |
| A green check read as "the architecture is intact" | Nobody can say which view each rule lives in |
| Every difference treated as a defect | Code is deleted before anybody looked up the history. Useful discoveries are lost |
| Every surprise treated as a better model | The design changes with no decision cited, together with the code that it approves |
| Missing required uses go unreported | The reports show only what is too much, never what is absent |
| The practice itself decays | Rules in the tool that the design doesn't mention, lists of known violations longer than the rules, design changes that only ever loosen |
| Drift | An interface grows from a handful of operations to dozens, many with one caller. Names in the code no longer match the design. Features land in whichever part was open. One change touches many parts |

When a kind of drift keeps coming back, turn it into a rule: state it, and it can be checked.

## Example

In a shop, a returned jacket has to go back into stock. The developer writes the stock table straight from Returns. Every import check is green, because Returns uses only the shared database session. The search for writes reports it.

1. **Evidence.** The statement is there, and the file belongs to Returns.
2. **Rule.** Only Stock changes stock levels. It protects a promise: nothing is sold that isn't there.
3. **History.** It came with a hurried fix. No decision mentions it.
4. **Harm.** Stock's own checks were skipped, and one shelf was wrong for a day.
5. **Decision.** An implementation defect. Behind it is a design flaw: Stock offers no way to take an item back. You add that operation to what Stock promises. The developer calls it and removes the direct write. A test returns an item, and checks the stock level.

## Done when
- The table says what may be used, what must be used, and that everything else is forbidden.
- Each rule has a reason, and somebody who may relax it.
- Each rule has a check, what the check misses, and what covers that.
- Each required use follows from a stated obligation, and the table doesn't contradict itself.
- Every open finding has a decision, or a question with a name and a date.
- Every exception has an end.

## Then open
- `cache/judging/evolutionary_architecture.md`: for promises beyond structure that must hold through every change.
- `cache/judging/which_one_fits_checking_design_conformance.md`: when you aren't sure whether a rule belongs in the build or in a review.
- `cache/describing/design_models_and_patches.md`: when a finding leads to a design change.
- `cache/describing/decision_records.md`: for the reason behind a rule or an exception.
- `cache/principles/information_hiding.md`: when people keep reaching around an interface.
- `subjects/parts_and_boundaries.md`: when the parts themselves are in question.
