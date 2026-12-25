# Compare the code with a design: docs version

Purpose
- Find where the code has left the design, even where no import shows it, and say which kind of difference each one is.

Use it when
- `working/compare_a_pair.md` has found a real difference, and you have to say what kind it is.
- The import check is green, and somebody concludes that the code follows the design.
- The code and the design disagree, and nobody has settled which one is right.

What to write down
- **Once, for all of it:** the design version, the revision of the code, the map from code to parts, what you didn't compare and why, and what your checks can't see. Name the code that fits no part. "99% mapped" is worth nothing when the last 1% writes the orders.
- **For each difference,** a record like this one from a shop. Fill it in from the top, because a faulty check makes the rest pointless.

```text
Difference: the courier callback cancels orders by itself
Where: Delivery, callback handler, line 72, commit 9c41e07
Evidence: an UPDATE on the orders table. A test run shows that no event is saved
Design says: "Only Orders changes an order. Each change is saved with its event."
History: came in with a hurried fix for a failing callback. No decision found
Harm so far: 31 cancelled orders whose items never went back into stock
Kind: implementation defect. Behind it a design flaw: Orders offers couriers no way to cancel
Decides: the architect
Settled when: the search finds no writer but Orders, and a test cancels by callback and finds the event
```

In which words
- Write "difference" until you know its kind. "Violation" is already a verdict.
- Quote the design. If its words are too vague to break, that is the finding.
- Say which relationship you compared: imports, calls, writes or events. Compare like with like.
- Write "the import rules hold at this revision", not "the code follows the design".
- Use the standard names of a reflexion model, which compares expected relationships with found ones. A **convergence** is in both, a **divergence** is only in the code, and an **absence** is only in the design.

How to compare it with the code
1. **Fix both sides:** one revision of the code, and the design version that applies, with the exceptions still in force. An exception names the rule, one operation, who allowed it and until when. A list of old differences isn't an exception. If the entry was never agreed, whatever you find is a question about the design.
2. **Check the context doc against the code.** If the doc is wrong, correct the doc first. That isn't a difference with the design.
3. **Sort each statement in the design entry.** If it's *allowed*, an absence is fine. If it's *required*, an absence is a finding. It's required when a law, an audit duty or a rule that must never break depends on it happening. In a complete list, whatever isn't there is *forbidden*. Ask the architect when the entry doesn't say which it is, whether its list is complete, or whether indirect use counts.
4. **Write the map.** When the first match wins, put a special rule before a broad one, or it never applies. Change the map only because of what a file contains, never because of the result.
5. **Pick a check that can see the rule,** from the table below. For one change, take the rows that it touches: a new relationship, writer, job, subscription, outside call, status, or read of private data. Ask a developer for the tests.
6. **Test the check** with a break that you know, in every form, and with one allowed case. A loose search for `orders` also hits `orders_archive`, and comments.
7. **Keep the line of code behind every result.** Five lines can stand behind one divergence, and fixing one of them leaves it there.
8. **Read the results.** A convergence can still go through a part's private code. A divergence is a candidate, not a verdict. An absence can come from a gap in the map. If the entry lists it as a known difference, the project manager plans it. If it was never built, it has no place in the design docs: tell the architect, who moves it into a design patch.

| The rule | Where to look | What that still misses |
| --- | --- | --- |
| Who may use whom, no cycles, public interface only | Imports between the parts | Code loaded by name, objects passed in, loops through events. It also counts imports that are only for type hints |
| Only one part writes this data | Every write to the table, in SQL and through the class that an object-relational mapper ties to it, sorted by part | Table names built from pieces, scripts kept elsewhere. Database roles catch these, but only if each writer has its own |
| What may start by itself | The settings of the scheduler and the deployment, against the list in the context doc | Scripts that somebody runs by hand. Ask for them |
| Who reacts to which event | Publishers paired with subscribers, topic by topic | Topic names built from settings |
| Who talks to an outside system | Who imports its client package. A check of your own parts skips this | Calls without that package. Look for its address and keys in the settings |
| Something always happens, such as a log entry for each read | Whether the call is there at all. Then a test that reads, and looks for the entry | Paths that the test doesn't take. An import doesn't prove a call |
| A business rule lives in one part | Read the shared folders, the page handlers, and everything you didn't compare | Whatever the reader overlooks |
| States, order, two at once | A test that does it, with two requests at the same moment | Timings that the test doesn't hit |
| A limit in the docs, such as a time limit or a number of retries | The settings, and the retries that are hidden in a client library | Retries by a proxy or a job runner |
| What a status claims | What the code knows when it sets it. Saved, sent, accepted and delivered are four different facts | What happened in the provider's system |

What a break looks like
- An import check calls all of these clean:
  - A job or a script writes another part's table over the shared connection. The owner's check, its event and its log entry are skipped.
  - The scheduler starts something that no list mentions.
  - One business rule stands in two places, such as two cut-off times that differ.
  - A business rule sits in a shared folder that the map leaves out.
  - A page handler decides what the owning part should decide.
  - The code has a status that the design's life cycle doesn't have.
- **Then name the kind.** Go down the rows, and stop at the first one that fits. Only the last two can be true together.

| Kind | The sign | What happens next |
| --- | --- | --- |
| Evidence error | The map, the search or the script was wrong | Repair the check, run it again, and record what went wrong |
| Below the design's level | It touches nothing that the design promises | No change. Note it |
| Design out of date | The change was approved, on record, and the design wasn't updated | The design catches up and cites the decision. The code stays |
| Unrecorded decision | Somebody knew the rule and chose otherwise, but nobody entitled to decide did, or no record exists | It gets decided now. Then the design or the code changes. A no is recorded too |
| Hold | The evidence or the decider is missing, and no promise is being harmed | Leave both sides alone. Name the open question, who answers it, and a date |
| Implementation defect | The design is current and right, and nobody chose to leave it | The developer fixes the code, and adds a check that would have caught it |
| Design flaw | The design is current, but wrong, too loose, or silent where it matters | The architect changes the design. The code may need a fix too |

- **The history decides, not the code.** The same line can be a defect, an unrecorded decision or an outdated design. Look in this order: the commit and its review, decisions (rejected ones too), the ticket, the people, chat. Chat shows that something was discussed, not that it was decided.
- **Writing it on purpose isn't choosing otherwise.** Find out which rule the writer was leaving, and why. If neither the record nor the writer can name one, nobody chose.
- **When there's no history,** the design is the intent. If a promise is being harmed now, tell the project manager at once, because that's an incident. The code goes back to the design, and the record says why. If not, hold. If the history turns up later, name the kind again.
- **When an approved change does harm,** take it back to whoever approved it, with the harm. Don't undo it quietly, and don't write it into the design quietly.
- **You classify and recommend.** When the design is right and the code breaks it, it's a defect for the project manager. When the design doesn't fit, or nobody can say which side is right, it's a pushback. Name the line that the code breaks. In a pushback, quote both sides, and the architect confirms the kind. Ask the owner only when what the rule protects is at stake, such as stock or private data.

Watch for
- Changing the design to match the code. That approves whatever got built, accidents included.
- Making the check pass: a wider exception, a looser rule, merged parts, a file moved in the map. The code is the same.
- Counting. One fixed and one new leaves the number the same. Track each difference by the import or the write behind it, not by its line number, which moves. One that comes back is new.
- A new result after a new tool or map. Run the old revision again before you say when it came in.

Done when
- Every statement in the design entry has a check that can see it, or is listed as unchecked.
- You've looked at jobs, scripts, shared tables and shared folders, not only at imports.
- Every difference has its line of code, the design's words, a kind, and somebody who decides.
- No design, map or check was changed to make a difference go away.

Then open
- `subjects/describe_a_structure.md` when the code side isn't written down yet.
- `cache/judging/conformance.md` to turn a rule into a check that runs on every change.
- `cache/judging/which_one_fits_checking_design_conformance.md` to choose between a look at one change, a check in the build, and a regular review.
- `agent_onboarding/default/engineer/skills/working/push_back_on_a_design.md` when the design doesn't fit, or nobody can say which side is right.
