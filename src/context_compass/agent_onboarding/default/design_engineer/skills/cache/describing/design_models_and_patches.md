# Design models and patches: docs version

Purpose
- Keep the context docs a true record of the code at one commit, and show where the code and the design have parted.

Use it when
- You write a patch that touches several parts, or aren't sure what belongs in the design, what in the context docs and what in the patch. For a small patch, `working/turn_a_plan_into_a_patch.md` is enough. For one difference, `subjects/compare_code_with_a_design.md` is.
- Someone wants the design edited so that it matches the code.
- A check reports a break, or has never reported one.
- Code has no design, and someone has to write down what it does.

The **design model** is what the system is meant to be: the HLD, the SDDs and the design entries. The **implementation model** is what the code does at one commit: the context docs. A **design change** is a proposed change to the design model, decided before the code changes. It has a ticket of its own, and its text stands in the architect's **design patch** until it's built. Your **docs patch** is something else: it says what the context docs will say after a change.

## What to write down

**In the context docs**

| What | Where you get it from |
| --- | --- |
| The parts that exist, and which one uses which | The code tree, extracted imports and calls |
| Which code writes each table | A search for writes, database logs or permissions |
| Processes, scheduled jobs, ways in | The settings for processes and jobs |
| Which code calls which outside system | Adapter code, network settings |
| What runs where, in each environment | Deployment settings |
| What the code does on chosen inputs | Characterization tests (tests that record what the code does now), traces, logs |

- **Tie every statement to a commit.** "Payments writes the orders table" is true of one commit, not for all time.
- **Take it from the code, never from your patch.** The patch was a forecast. After the build, read the code again. Where the code turned out different, that is a finding.
- **Treat it as a guess until it is checked.** An extraction can miss things, and a wrong mapping gives confident, wrong findings.
- **Write down a defect as it is.** If the code does what the design forbids, say what it does, and point to the finding.

When nothing is written down yet, go through the table from top to bottom. For the last row, ask a developer for tests that record the key behavior.

**In your docs patch, before a change**
- The commit and the design version that it starts from.
- Each statement in the context docs that will change: before and after, quoted.
- What stays the same, where a reader would expect a change.
- Why, who decided, and what else was considered, in a line each.
- What changes with it in the checks, such as the list of allowed calls.
- The sentence in the design that allows the change, or the line of the design patch that it builds. If a sentence in the design docs would become false, and no signed design patch says so, stop. A design change has to be signed off first.

```text
Patch: Payments tells Orders that an order is paid
From: commit 9b1e07c, design 1.4
Allowed by: entry Payments, "may use Orders". Entry Orders, "Only Orders writes orders."
  The patch restores that promise, so it needs no design change.
Why: an order that Payments marks itself gets no receipt and no log entry (difference 12).
Decided by: the architect. Also considered: a second writer. Rejected, entry Orders forbids it.

src_components, Payments
  before: "Writes: payments, and the status in orders (difference 12). Calls: no other part."
  after:  "Writes: payments. Calls: Orders (mark_paid, after a payment callback)."
src_components, Orders: no change. It already offers mark_paid.
src_architecture, calls between the parts: adds Payments -> Orders.
tests_components, Payments: adds the test that a callback leaves a receipt and a log entry.
Checks: the search for writers of orders now expects only Orders.
```

**For every real disagreement that the design entry doesn't name yet, a finding on a ticket.** When the design is right and the code breaks it, it's a defect: open a ticket. When the design doesn't fit, or nobody can say which side is right, ask whoever decides the design, and quote both sides.

```text
Difference 12: Payments writes the orders table itself
Where: Payments, callbacks.py, line 52, commit 9b1e07c
Evidence: the search for writers of orders, confirmed by reading. It sets the status to paid itself.
  Orders isn't called, so no receipt goes out, and nothing goes into the order log
Design says: version 1.4, entry Orders: "Only Orders writes orders." Decision 6
History: came in five weeks ago, with "make the failing payment callback work". No decision record,
  no design change. The review doesn't mention the rule
Harm so far: 31 orders, none with a receipt or a log entry
Kind: implementation defect
Decides: the owner, about the missing log entries. The defect itself goes to the project manager
Settled when: the search finds only Orders, and a test shows the receipt and the log entry
```

## In which words

- **"Does" for the code, "must" for the design, "will" only in a patch.** "Should" hides which of the three you mean.
- **Permitted or required, for every dependency.** It decides whether a missing call is harmless or a finding.
- **Deliberate, only with a reason.** A departure is deliberate only when someone knew that the design said otherwise, and chose differently for a reason that they could state. Writing the code on purpose isn't enough.
- **Quote the design's sentence.** Don't retell it.
- **"History not found", with the places where you looked.** Don't write "no reason".
- **Both dates, when a decision was written down late:** when it was made, and when it was recorded. Never backdate.
- **A status says what the system has recorded, not what happened in the world.** "Sent" means that the provider took it, not that someone read it.
- **Beside "no findings", what the check can't see.** Otherwise it reads as "no breaks".
- **Never cite a characterization test as intent.** It shows what the code does, not what was meant.

## How to compare it with the code

1. Write down the design version and the commit.
2. Assign each folder of code to one part. Write down what you leave out and why, such as shared helpers. What you leave out must never hold a business rule.
3. Take the allowed calls from the design. Mark each one as permitted or required. If the design doesn't say which, ask the architect.
4. Pull the real calls out of the code, and sort them. This is called a reflexion model. A *convergence* is intended and there. A *divergence* is there and not intended. An *absence* is intended and not there.
5. Read the result by the kind of rule:
   - The call is only permitted: an absence is harmless.
   - The call is required: an absence is a finding.
   - The call isn't on the list: that is a question to look into, not yet a verdict.
6. Look for what imports can't show, with the table below.
7. **Show every check a known break before you trust it.** A check that has never failed may be unable to fail. Have a developer try every spelling: `import shop.refunds`, `from shop.refunds import api`, `from shop import refunds`, `from .. import refunds`. A simple check misses the last two. Add one allowed import, which it must not report.
8. Let the automatic checks run on every change. Go through all of this again at every release.

| Way to check | Shows | Can't show |
| --- | --- | --- |
| Imports against the allowed calls | Which part names which | Writes to tables, modules loaded by a name built at run time, objects passed in. It also counts imports that exist only for type checks |
| Private imports and cycles | Use of another part's inside | Writes over a shared connection |
| Search for the writers of a table | Code that writes it | SQL built at run time or split over lines, writes through an object-relational mapper. It also catches comments |
| Imports of outside packages | A part that reaches an outside system without owning its adapter | The same things as the first row |
| Characterization tests | What the code does on chosen inputs | Whether that is meant, and paths that nobody tested |
| Traces and logs | Paths that were taken | Paths that weren't taken while you watched |
| Measures of a quality goal | Whether the measure was met | Why, and anything outside the measure |

Take the cheapest check that can see the kind of relationship that your rule is about. None of them shows that the design itself is right.

**Read a change against the design.** If the design doesn't already allow what you find, and no accepted design change covers it, stop and raise it.

1. Does it add a dependency between parts? Is it allowed?
2. Does it write data that another part owns?
3. Does it change a public interface, or what a contract says about before, after, errors or repeats?
4. Does it add, remove or reorder a state or a step in a lifecycle?
5. Does it read or store protected data? Is every access logged?
6. Could it change how a quality goal is met, or its measure?
7. Does it rest on a decision that no record explains?

## What a break looks like

**Signs in the code**
- A part imports, calls or writes something that its design entry doesn't allow.
- The same business rule in two places, such as two different cut-off times.
- A status or a transition that the design's lifecycle doesn't have.
- An outside system's package, imported by a part that doesn't own the adapter.
- Raw SQL against another part's table.
- "Temporary", "bypass" or "for now" in a comment beside a boundary.
- A test that asserts what the design forbids.

**Signs that the design has gone stale**
- Names that the code no longer has, or code that the design never mentions.
- A version far behind the release, or none.
- Quality goals without a measure, or with one that nobody checks.
- Nobody is named who decides, or the one who is named has left.
- "Ignore that section, it's old."

**What the finding is**

Answer these in order. You classify and recommend. In a pushback, the architect confirms the kind.

1. **Is the evidence sound?** Check the commit, the extraction and the mapping of code to parts. A wrong mapping looks just like a real break.
2. **Which design version applies, and what exactly does it say?** Quote the sentence and the decision. A vague rule can't be broken precisely.
3. **What does the history show?** Look at the commit that brought it in, then the decision records and design changes, rejected ones too, then the ticket, then ask the people. Chat comes last. It can show that something was discussed, not that it was decided.
4. **What does the difference put at risk, and what has it already done?** Name the promise.
5. **Who decides?** Take it to whoever owns that part.

| Kind | The sign | What you do |
| --- | --- | --- |
| **Implementation defect** | The design is current and right. The code left it, and nobody chose that: a mistake, a rule that nobody knew, a side effect | It goes to the project manager, without a design change. Name the check that would have caught it |
| **Design flaw** | The design is current, but wrong, too loose, or silent where it matters. It can't keep one of its own promises, even when the code follows it | Take the sentence and the proof to the architect. If the code broke a promise too, that part goes to the project manager |
| **Design out of date** | Someone with the right to decide approved the change, that is on record, and only the design lags | Take the approval to the architect, for a small catch-up change |
| **Unrecorded decision** | The departure is deliberate, but nobody with the right to decide did, or it left no record | Ask whoever owns the part to decide now. Yes and no both get recorded |
| **Evidence error** | The check misread the code: a wrong mapping, a bad extraction, a false match | Get the check repaired, and run it again. Write down what went wrong |
| **Below the design's level** | Nothing that the design promises is touched | Note it. Refine the mapping if it keeps coming up |
| **Hold** | The evidence or the right to decide is missing, and no promise is being harmed | Leave both sides alone. Write down the next question, who answers it, and when |

The same code can be any of these. The history makes the difference.

## Watch for

- **The design changes by decision. The context docs change by observation.** Mix the two, and a break can't be seen any more, because the reference moves with the code.
- **Never edit the design to match the code without a decision by whoever owns that part.** The edit would approve whatever was built, accidents included. Afterward nothing shows the difference.
- **Never undo code that carries out an approved decision just because the design lags behind.** Look for the approval before you call it a defect.
- **When nobody can find the history, the design is the intent.** Restore it if a promise is being harmed. Otherwise put the finding on hold, with a name and a date.
- **Never invent records to fill a gap.** Report the gap, with its dates and numbers.
- One finding that is two: the code broke a promise, and the design allowed it. Write down both. Fixing one doesn't fix the other.
- Counting findings. One gets fixed, a new one appears, and the number stays the same. Follow each one by what it is. One that comes back is new.
- A check that gets switched off because it finds too much. Write down the known breaks, and let it fail only on new ones.
- An exception that is wider than it has to be. It names the script, the operation, who owns it and when it ends. A whole part is never exempt.
- A list of allowed calls that was changed to make a check pass. It changes only together with an accepted design change.
- More and more catch-up changes. Changes get approved without a look at the design. Report that as a finding of its own.
- A recovered description that turns into "the design". It says what the code does. The owner still has to say what was meant.

## Done when

- The context docs name their commit, and every statement that the change touches was read from the code after the build.
- The developer has confirmed them.
- Where the code came out different from your patch, there is a finding.
- Every check that you rely on has reported a known break at least once.
- Every finding quotes the design, shows its history, and has a kind, someone who decides, and the check that will settle it.
- You have changed nothing in the design.

## Then open

- `cache/judging/conformance.md`: to say what a check has to see, and to record it
- `cache/judging/which_one_fits_checking_design_conformance.md`: when you don't know yet which kind of check a rule needs
- `cache/describing/architecture_description.md`: when the design is written as views for different readers
- `subjects/compare_code_with_a_design.md`: for a quick pass over one part
- `subjects/describe_a_structure.md`: to write what you found into the context docs
