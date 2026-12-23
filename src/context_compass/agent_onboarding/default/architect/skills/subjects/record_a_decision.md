# Record a decision, and replace it: design version

Purpose
- Keep the reasons that a later reader needs, so that nobody undoes a choice blindly, or follows one that has been replaced.

Use it when
- Something was chosen, refused or put off, and others will build on it.
- A new choice takes over from an old one, for everything or for some cases.
- The code does something that a decision rules out.
- The same question about a reason keeps coming back.

Don't use it when
- The choice is hidden inside one part and cheap to undo. A comment in the code is enough, however odd the choice looks.
- It's a house rule, such as naming. That belongs in the style guide.
- It's about what the product does, such as "returns are free for 30 days". That's the owner's rule, and it belongs with the requirements. Record what the structure does to keep it, and name the rule.
- It's which vendor to use, and an adapter hides the vendor from the other parts. Record the rule that vendors sit behind adapters. The vendor itself needs a record when only one can meet a law, or when its interface leaks into the core.

Ask first

Does it need a record? Yes, when one of these is true:
- Others build on it.
- Undoing it takes work in several places, moves data or reopens a contract.
- It sets a quality, a boundary, or who is responsible for what.
- It touches one of those, and it looks odd enough that somebody would undo it blindly.

The size of the change says nothing. One line can decide who may change an order.

These get missed, because they don't look like decisions:
- A refusal, or a choice not to do something.
- "Not yet", when people could take it for settled.
- A default that a goal relies on, such as the database's isolation level (how it treats two changes at once).
- A choice made in a hurry, during an outage.
- "Fine for now" in a review.
- Who owns which data, and who may call whom. Choosing a database feels like a decision and this feels like a detail, so decision logs fill up with tools.

Then ask the owner:
- Does it hold for everything, from now on? Or only for some cases, or from a switch-on?
- What would make us look at it again?
- Do you accept it? Ask that when the record is about what was promised, or about anything they agreed to. You can draft it, but you can't accept it for the owner. A record about how it's built is yours to accept, and it says that you did.

What it costs

A record for every small choice buries the ones that matter. Use the lightest form that lets a later reader understand the choice and check it.

| The situation | The form |
| --- | --- |
| One option is clearly right once the pressures are written down | Short: context, decision, consequences |
| A refusal | Shortest: the problem, the options, why not, and which new evidence would justify asking again |
| Several options that a reasonable person could pick, a dispute, money, protected data, an outside contract, or a check that has to be built | Full: add what drove the choice, each option with its best argument, and how the choice gets checked |
| A law or an auditor | Add the assumptions, and the requirement that it serves |

Rules
- **One decision in one record.** When only half of it changes, nobody can say which half still holds. "And also" is the sign.
- **The context describes, and doesn't sell.** It names the pressures on both sides. Have somebody who knows the situation check each fact. A fluent context can be wrong in its details.
- **The decision answers a concrete question with yes or no.** "We respect privacy" doesn't say whether an address may be cached.
- **List what it costs and what it rules out.** End with "Revisit if".
- **Never rewrite an accepted decision.** When the code does something else, fix the code or get a new decision. If you change the record to fit, the log says that we decided what we built, and nobody can see that it was changed. Only these may change: the status, links, dated notes, the moment it took effect, the marks on its checks, and typing errors.
- **Keep refused and replaced decisions, and never reuse a number.** Other documents point to them.
- **A check in a record is only a plan.** Mark it "built", or "not built yet" with a name and a date.
- **No secrets and no personal data.** If some got in, put "[removed]" in their place, add a dated note that says why, and revoke a leaked password. Keep the record.

Steps

To write one:
1. Write it before the code. That matters most when several parts depend on the choice, or when people disagree. In an outage, write it right after, with the true time of the decision and the time of writing. Never backdate, and say which reasons you pieced together later.
2. Write the context as if the choice were still open. Then the options, the decision and the consequences.
3. Give it the status "proposed". While it has that status, you may rewrite it. Say what nobody may build until it's settled. If people disagree, keep each position with its reasons.
4. When it's accepted, name it in the design next to what it explains.

To change one, look at what happened:

| What happened | What you do |
| --- | --- |
| Something else was decided | A new record that replaces the old one. The old one gets the status "superseded by", with the new number |
| A new decision takes over some of the cases | A new record that says which cases, and that the old one still governs the rest. The old one stays accepted, and points to the new one |
| It's carried out differently, a consequence turned out wrong, or a review confirmed it | A dated note at the end. Leave the foreseen consequence as it was |
| You go back to the old way | A new record that replaces the one in between. Don't reopen the old one |
| A refused idea returns with new evidence | A new record that points to the refusal |
| It's retired, and nothing takes its place | The status "deprecated" |
| The code holds a choice that no record explains | Get it decided: a promise by the owner, how it's built by you. Accept it in a record that says when it was written, or refuse it and have the code changed |
| Two accepted decisions claim the same case and disagree | The owner settles it when it's about what was promised or agreed to, and you do when it's about how something is built. The newer date or the higher number doesn't win |

What to write in the design
- A title that states the decision, such as "Only Stock changes stock counts". Then the context, the decision and the consequences.
- Status, who decided, and which parts it applies to. A refused one names its parts too, so that people find it before they change them.
- The day it was accepted, and the moment it takes effect. Until that moment the old decision governs. If it starts with an event, name the event, and fill in the moment afterward.
- What it replaces, and what replaced it, with the cases.
- What holds today goes in the design itself. The log shows how it got there. A decision that only one part has to know stands in its design entry, with the reason. One that several parts build on, or that the owner agreed to, goes in the log. Keep the log in the HLD while it's short. Move it to separate records, with the same numbers, when several people change it at once or it gets hard to read. They live in `system_docs/design/decisions/`, with an `INDEX.md` and plain numbers. That also works before there is an HLD. Until then, the ticket with the decision can be the record too, if the design entry points to it.

What to look for in a plan
- It doesn't name the decisions for the parts that it touches, the refused ones included.
- It builds something that was refused, and brings no new evidence.
- It depends on a decision that's still "proposed".
- It changes a record to make it fit the code.
- It takes over a default that a goal relies on, and doesn't say so.

Watch for
- "Best practice", "modern" or "clean" in the context, and nothing that speaks against the choice.
- Reasons that lead back to no goal, limit or rule that was agreed. The choice came first.
- An option with nothing good about it. It was probably never considered.
- A table of options that was made afterward. It looks as if somebody had weighed them.
- "Superseded" on a decision that still governs some cases.
- "Proposed", long after the code went live.

Example

```text
3. An order is confirmed in one step
Accepted 2026-01-12, in effect since then. Applies to: Orders
Replaced in part by decision 11, for orders on account, from 2026-05-04T06:00Z

11. Hold an order on account until its credit is approved
Accepted 2026-04-13, in effect from 2026-05-04T06:00Z. Decided by: owner
Applies to: Orders, Credit, Stock. Replaces decision 3 in part, for orders on account
Context: A credit check can take a day. Confirming first ships goods that are
never paid for. Reserving stock after the check sells the last item twice.
Decision: We will hold the order and its stock until Credit approves it, or for
one day. Decision 3 still governs every other order, and every earlier one.
Consequences: Nothing ships without credit. Held stock can't be sold for a day.
Revisit if held orders keep other customers from buying.
```

An order on account from April 20 falls under decision 3, and so does one from 05:00Z on May 4. Decision 11 was accepted by then, but not in effect. The cases and the moment decide, not the newest record.

Done when
- Somebody who disagrees would call the context fair.
- You can hold code against the decision, and say yes or no.
- At least one consequence is a cost.
- The record says whether it governs today, and since when.
- Somebody who wasn't there finds the right decision for one old case and one new one.

Then open
- `cache/describing/which_one_fits_recording_a_decision.md` when you're not sure about the form or the place.
- `cache/describing/decision_records.md` for the full forms, and to keep a log in order.
- `cache/describing/design_models_and_patches.md` when the decision changes the design.
- `cache/judging/conformance.md` when the code and a decision disagree.
- `subjects/test_a_design.md` before you accept something that's hard to undo.
