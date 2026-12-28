# Turn a plan into a docs patch

Purpose
- Show what the context docs will say after a change, before there is any code. A docs patch isn't only paperwork: writing it shows the holes in a plan.

Use it when
- Somebody plans a change that makes a line in the context docs untrue, or adds something that they don't say yet. Also when an answer changes an open docs patch.

Open first
- The plan, the design or the design patch when there is one, and the sections of the context docs that the plan touches. When another open patch touches the same section, start from what that one says, and write down that yours builds on it. When the other one is dropped, lands later or comes out differently, yours has to be corrected.

Steps
1. Read the sections as they are today. `git log --oneline -- context_compass/system_docs/src_components.md` shows which tickets changed them last. When one of them isn't true now, or leaves out something that the change builds on, put it right first, in a commit of its own. Otherwise the patch mixes a correction with a change. When the part has no entry yet, first write down what the change touches, as the code does it today (`working/write_the_first_docs.md`).
2. Ask of every statement in those sections: will it still be true afterward? And what is new, that none of them says yet? Search all four documents for the names of what changes, because other parts' entries often say the same thing. If they all stay true and nothing is new, write "none needed" and pass it on.
3. Quote each one that won't, before and after. Add what is new, what must hold, and what stays the same where a reader would expect a change.
4. Quote the line of the design that this change builds or that allows it: from the design patch, or from the entry. Say what changes in the tests and checks.
5. Add why, who decided, and what else was considered, in a line each.
6. Look at the ticket again before you hand the patch on. An answer can come in while you write.

How small a patch can be
- Every section that the contract asks for is there (`component_patch_contracts.md`, `architecture_patch_contracts.md`). A section in which nothing changes says so in a line. For a small change, the whole patch is short. From a shop:

```text
component_patch_stock.md, from commit 4f2c1a9
Purpose and boundary: Stock counts what is there, and gives it away.
Why: two orders got the last item. Decided: in the plan on ticket 4.
Also considered: a second look after the sale. By then, both customers have a "yes".
Allowed by: entry Stock, "Never gives away more than it has."
Before and after
  before: "`reserve` reads the count, and then writes the new one."
  after:  "`reserve` lowers the count in one statement, if enough is left."
  stays:  what callers give and get. "Sold out" still means that nothing was taken.
  must hold: every other writer of the count does it the same way.
Failure modes
  before: "Two at once can both get the last item. OPEN FINDING, ticket 4."
  after:  gone. One of them gets "sold out".
Validation
  new:    `test_two_buy_the_last_one`, two at once on the real storage.
Same line elsewhere: Orders, Inputs. "Stock reads the count first" goes.
No change: interface, state and lifecycle, dependencies and order. Open questions: none.
Control flow: in `code_description_patch_stock.md`, because two can come at once.
```

- Line numbers, indexes and the graph are brought up to date without a patch. New instructions for a language model take one, because they change what the code does (`cache/language_models/a_language_model_inside.md`).
- When only a part of the plan is held, write the patch for the rest.

Write down
- The docs patch in `system_docs/patches/active/<id>/`, and its folder on the ticket. The id is the ticket's number and a few words, such as `4_two_orders_at_the_same_moment`. When the design patch of this piece stands in another folder, name that one at the top.
- Its files: `component_patch_<part>.md` for each part. `architecture_patch.md` with what `src_architecture` will have to say differently, such as a boundary that moves, or a program, a job, an outside service or a way in that comes or goes. When that is nothing, one line in it says so. And `code_description_patch_<part>.md` when one of its triggers is there: a complex flow, several ways to fail or to go back, or things that happen at the same time, in an order, or twice.

Stop when
- The plan is too vague to say what will be true. Or when your patch and the design don't fit together: quote both, and ask whoever decides the design.

Done when
- Whoever builds can start from it without asking what changes.
