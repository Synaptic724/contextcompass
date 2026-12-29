# Architecture conformance: docs version

Purpose
- Show where the code has left the design, with proof, and say what the check couldn't see.

Use it when
- The structure changed, or a release is near, and the code has to be held against the whole design.
- A rule of the design gets a check in the build, and you record what it sees and what it misses.
- A check reports a difference, and somebody has to find out what it means.
- You update the context docs, and the code doesn't do what the design says.
- The results changed, and nobody knows whether the code did it or the check.
- A milestone is reached, and nobody has read the code for blurred structure.

## What to write down

**In the context docs: what the code does now, also where it breaks the design.** Mark such a place as an open finding, and give its name. It is a known difference only once the design entry says so too. Don't write what the design wanted as if the code did it. Don't touch the design either.
- The uses between the parts, as the code has them, and who writes which data.
- The **map**: which code belongs to which part. Record its rules in their order, and everything that isn't compared, with the reason.
- Every **entry point**: each scheduled job, each handler that is chosen by configuration, each script that somebody runs by hand. Say what starts it and which part it belongs to. Where parts exchange events, say who publishes each one and who subscribes.
- Every check: the rule behind it, when it runs, what it can't see, and what covers that.

Uses and entry points go into `src_architecture`, the map and the writers of data into `src_components`, and the checks into `tests_architecture`.

**In the patch, before a change of structure.** Say what those records will hold afterward: the uses that come and go, the map rules and their place in the order, new writers and entry points, the checks that change, and the known differences that this change ends.

**With every result: what it covers.**
- The revision of the code, the version of the design, and the exceptions in force.
- The view: imports, calls, traces, data writes or events.
- The extractor with its version and settings, and the map.
- Every use that the map couldn't place, by name. "99% are mapped" is worth nothing if the rest writes the orders.
- The known blind spots, and what covers them.

**For each finding that the design entry doesn't name yet,** on its ticket. When the design is right and the code breaks it, it's a defect: open a ticket. When the design doesn't fit, or nobody can say which side is right, ask whoever decides the design, and quote both sides. Either way, write down:

| Field | Example from a shop |
| --- | --- |
| Difference | Returns writes stock levels directly |
| Where | The part, the file, the line and the revision |
| Evidence | The search for write statements, with the current map |
| Design says | "Only Stock changes stock levels", quoted from the design entry |
| History | Came with a hurried fix. No decision on record |
| Harm so far | Skips Stock's own checks. One shelf was wrong for a day |
| Kind | Implementation defect, with a design flaw behind it: Stock has no way to take an item back |
| Decides | The architect |
| Settled when | The search finds no foreign write, and a test returns an item and checks the level |

`subjects/compare_code_with_a_design.md` uses the same fields and the same kinds.

**The list of known differences.** Give each one a name that stays the same: who uses what. The project manager follows them by that name. Take an entry off when it is fixed, so that a return counts as new.

## In which words

| Write | Not | Because |
| --- | --- | --- |
| "The imports of Returns follow the table of allowed uses at this revision" | "The system conforms" | No check sees every kind of relation |
| "Candidate", until the evidence is checked | "Violation" | The check, the map or the design may be wrong |
| "Newly visible", until the old revision was run under the new setup | "New" | The use may be older than the tool that found it |
| "Not compared: technical helpers" | Nothing at all | Silence reads as "fine" |
| "Missing and required", or "missing and allowed" | "Missing" | Only the first is a finding |
| "Erosion" when a stated rule is broken. "Drift" when no rule is broken but the shape blurs | One word for both | A check can find erosion. Only a reader finds drift |
| "Returns to Stock's tables, fixed. Messages to Stock's tables, added" | "Still two" | The count hides both |
| "Two uses, seven lines of code" | "Seven violations" | One use can stand for many lines. Fixing one line may leave it in place |

## How to compare it with the code

**When:** a full report with every design change that touches the structure, the list of entry points at every release, and a read for drift at every milestone. The automated checks run on every change by themselves.

1. **Take the design that is in force.** If a rule was only a sketch, or nobody agreed on it, report a discovery, not a violation. Ask the architect whether it should be a rule.
2. **Choose for each rule the view that can show a break.** Only compare like with like.

| View | Sees | Misses |
| --- | --- | --- |
| Imports | Every import statement | Modules loaded by a name that is built at run time, objects passed in, handlers chosen by configuration. Also reports imports that exist only for type hints |
| Calls | Which function calls which, where a tool can resolve it | Calls through interfaces and callbacks |
| Traces | What really ran | Everything that wasn't exercised: the nightly job, the error path, the feature that is switched off |
| Data access | Which code writes which table | Statements built from pieces, writes through a mapper, outside scripts |
| Events | Who publishes and who subscribes | Subscriptions made at run time |

3. **Compare.** Put both ends of every use through the map, and hold the result against the design. This is a **reflexion model**, with three results:
   - **Convergence**, in both. The use exists. That doesn't show that it is used properly: it may reach for private code.
   - **Divergence**, only in the code. A candidate.
   - **Absence**, only in the design. A finding when the use is required, and harmless when it is only allowed. Look at the map first. An incomplete map looks the same.
4. **List what was left out.** Then refine the map or the extraction, and run it again. Several rounds are normal.
5. **Judge each candidate with five questions, in this order.**
   - **Evidence:** open the line of code. Check the revision, the use and the map.
   - **Rule:** quote it from the current design. A vague rule can't be broken exactly, so send it back to the architect.
   - **History:** find the commit, the pull request and any decision. If nobody can find one, the design counts as what was meant.
   - **Harm:** name what the rule protects, and what has happened already.
   - **Owner:** say who decides. For a plain defect, nobody has to. Otherwise that is the architect. When the rule protects something that people rely on, it is the owner too.
6. **Name the kind. You classify and recommend, and others decide.**

| What you found | Kind | What follows |
| --- | --- | --- |
| Nobody chose to leave the design | Implementation defect | The code is fixed, and a check catches it next time |
| The rule is wrong, or too strict to follow sensibly | Design flaw | The architect changes the design with the owner |
| A decision on record, dated before the change | Design out of date | The architect updates the design and names the decision. The code stays |
| Somebody left the design on purpose, without the authority or without a record | Unrecorded decision | Whoever owns the rule decides now, on record |
| The extractor misread a name, or the file sits in the wrong folder | Evidence error | The check or the map is repaired and run again. The old result is kept |
| It touches nothing that the design promises | Below the design's level | No change. Note it |
| Evidence or authority is missing, and nothing is harmed meanwhile | Hold | A question with a name and a date |

One finding can be two of these: a shortcut, and the missing operation that led to it. Report both.

What was never built is open work, and no finding. It belongs in a design patch, and not in the design docs. When it stands there, tell the architect.

7. **Read for drift.** No check does it for you. Read the code with the design beside it at each milestone, and look for the signs below.
8. **Write down what you couldn't see.** An empty list of findings needs this most.

**When the code has no design yet,** the same comparison explores it. Look first for rules that are there already: contracts in the configuration, tests about architecture, a stored list of old violations. Then sketch the parts and uses that you expect, and compare. Each difference improves the sketch, so run it again. Report the result as what the code does, never as what was meant.

These rules hold for every version of this skill, in the same words:
- **Check the evidence before anything else. Until then a difference is a candidate, not a violation.**
- **Never edit the design to match the code, and never loosen a check to make it pass. Only whoever owns the rule decides that.**
- **Compare known violations by name, never by count. The list only shrinks.**
- **Correct the map only for a reason that doesn't depend on the result. Never merge two parts to make a finding go away.**
- **Keep the file and line behind every arrow.**
- **When the design changes, change the rules, the map and the checks together with the code, after the design change is agreed.**
- **A passing check speaks for one view only. It says nothing about blurred structure, and nothing about behavior.**

## What a break looks like

**Erosion, a rule is broken:**
- A use that the design doesn't list, or an import of another part's private code.
- A write to data that another part owns. Every import check can be green meanwhile.
- A required use that is missing, or an import for it that nothing calls.
- A job, a handler or a script that is on no list.

**Drift, no rule is broken:**
- A public interface grows from a handful of operations to dozens, many with a single caller.
- The code uses other names than the design, so that nobody finds a part by its name.
- The same business rule stands in two places, or in a shared folder.
- Features land in whichever part was open at the time. One small change touches many parts.

**The checks themselves decay:**
- The tool holds rules that the design doesn't mention.
- The list of known violations is longer than the list of rules, or it only grows.
- A check exists, and the build doesn't run it.
- Design changes only ever loosen rules, cite no decision, and arrive together with the code that they approve.

## Watch for
- **A better view looks like worse code.** After a new extractor or a corrected map, run the old revision under the new setup. Only then say when a difference came in. Keep each old result with the map that it was made with.
- **A corrected map without a reason in the code.** "This file holds stock rules, so it belongs to Stock" is a reason. "The finding went away" isn't.
- **A map rule that never fires.** Where the first match decides, a broad rule in front hides the specific one behind it.
- **Coarser parts.** Merge two parts, and nobody can ask about the use between them anymore. It is still in the code. Choose the coarsest parts that still keep apart the cases that matter.
- **One helper in two parts.** One import can then show up as several uses. Report them as possible, and settle first who owns the helper.
- **An untested check.** Ask to see it fail. Give the developer the list of forms that it has to catch: an import inside a function, a relative one, a statement over several lines.
- **An exception past its date.** The permission has ended, and the use is still there. That is a finding again.

## Done when
- Every result says what it covers, and what it couldn't see.
- Every finding has its line of code, the design's words, its history, the harm so far and a kind.
- Every finding has a decision, or an open question with a name and a date.
- The context docs say what the code does, also where it breaks the design, and name the finding there.
- The design is unchanged, except where the architect changed it.

## Then open
- `subjects/compare_code_with_a_design.md`: for one part and its design entry, also when no check exists yet.
- `cache/describing/design_models_and_patches.md`: for the patch, and for what belongs in the design and what in the context docs.
- `cache/describing/structural_and_behavioral_views.md`: to choose and record a view.
- `cache/judging/which_one_fits_checking_design_conformance.md`: when a rule keeps breaking, and you want to suggest where to check it.
