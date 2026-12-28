# Trunk-based development: coding version

Purpose
- Land unfinished work on the shared line in small steps that each keep the product working.

Use it when
- Your change is too big for one landing.
- You replace something that other code calls.
- You add, change or remove a feature flag.
- An older version that is live needs an urgent fix.

## Don't use it when

- **Nobody can trust the checks.** Landing fast with weak checks hands broken work to everyone. First write a quick and reliable check of the riskiest places where parts meet.
- **Old and new can't exist side by side.** A flag on a screen can't make an old reader understand a new record. Ask for one controlled move, or for another design.
- **A certification forbids preliminary code on the shared line.** Then that change stays on an isolated branch, and you check it together with the line as often as the rule allows.

A small, whole change just lands. Leave these out when you don't need them:

- **A flag for preparation.** A change that keeps the behavior the same needs none.
- **A flag for something that an installation can open.** If the date and the group are settled by then, leave the new route unconnected until that version. You save the extra tests and the removal.
- **A run-time setting for a switch that can wait for the next version.** Then choose the implementation in code.

## What it looks like in code

To land a change is to put it on the shared line, often called trunk or `main`. A slice is a change that can be understood, checked and landed by itself. A feature flag is a setting that decides which behavior runs.

A big change lands as slices, in this order:

1. **Prepare.** Change the structure and keep the behavior, or make the readers accept the old and the new form.
2. **Add.** Put in the new paths, switched off or out of reach. The tests run them switched on, against substitutes that send nothing real.
3. **Connect.** Run the whole path from start to end in test. The product also has to run with all of it asleep.
4. **Open.** Let a limited group in. Everyone else keeps what they had.
5. **Clean up.** Remove the flag, the old path and the tests that only served the rollout.

**A flag that guards the effect.** A shop tries out a weekly box:

```python
from typing import Optional


def may_start_box(allowed: bool, in_trial: bool, flag: Optional[bool]) -> bool:
    """Decide on the server, right before a box is created. None means that the flag can't be read."""
    return allowed and in_trial and flag is True


def may_cancel_box(allowed: bool, owns_box: bool) -> bool:
    """Someone who already has a box keeps this, whatever the flag says."""
    return allowed and owns_box


assert not may_start_box(allowed=True, in_trial=True, flag=None)
```

**A replacement behind one interface** (branch by abstraction). The callers keep one name. The old version answers first, and the new one lands beside it:

```python
from dataclasses import dataclass
from typing import Callable, List, Optional


@dataclass(frozen=True)
class Order:
    """A paid order. Older orders have no address name."""

    number: str
    cents: int
    address_name: Optional[str] = None


Renderer = Callable[[Order], str]


def handwritten(order: Order) -> str:
    """The text that the shop sends today."""
    place = f" to {order.address_name}" if order.address_name else ""
    return f"Order {order.number}{place}: {order.cents / 100:.2f}"


def from_template(order: Order) -> str:
    """The replacement. It has landed, and nobody calls it yet."""
    template = "Order {number} to {place}: {total:.2f}"
    return template.format(number=order.number, place=order.address_name, total=order.cents / 100)


def differing(orders: List[Order], old: Renderer, new: Renderer) -> List[str]:
    """Return the orders with different texts. This only compares, and sends nothing."""
    return [order.number for order in orders if old(order) != new(order)]


render_receipt: Renderer = handwritten  # callers know this name, and only this line chooses

orders = [Order("A1", 1250, "Office"), Order("A2", 900)]
assert differing(orders, handwritten, from_template) == ["A2"]
```

The old record shows the fault: the new text says "to None". Next you fix it, change the one line that chooses, and check every caller. Then you delete the old version.

## Rules

**1. There is one shared line, and work joins it in small steps.**
- Why: the combined program gets tested early. When it fails, there are few changes to search.
- Do: cut a slice that you can explain. Say what changes, what must still work, and how someone else can check it.
- A release branch doesn't break this rule. It is cut from the line for one version, it takes only fixes, and it goes away afterward.
- What breaks: several people build a feature on a branch of its own. Changes pile up there, even when it gets a copy of the line every day.

**2. Only landing counts.**
- Why: when you pull the line into your branch, you see the work of the others. They still don't see yours. The time that your change waits for its review counts too, because everyone goes on without it.
- Do: ask for a needed review early, while the change is small. Land it, and delete the branch.
- In this team, one shared folder is on one branch. Switching it switches it for everyone. So commit small changes straight to the shared line. Use a short branch only in a separate copy, for example when the owner wants a pull request for every change (`cache/practices/git_in_one_folder.md`).
- What breaks: you feel up to date, and nobody knows how your code works with theirs.

**3. Check the combination that will land, then the commit that landed.**
- Why: a merge without conflicts only means that the texts fit. Someone may have changed an answer that your code relies on:

```python
from typing import NamedTuple


class StockLabel(NamedTuple):
    text: str
    in_stock: bool


def stock_label(count: int) -> StockLabel:  # landed today. It used to return "" when sold out
    return StockLabel(f"{count} left" if count else "Sold out", count > 0)


def can_order(count: int) -> bool:  # your change, written for the old answer
    return bool(stock_label(count))
```

- `can_order(0)` is now true, because a tuple with fields always counts as true. Nothing conflicts and nothing crashes, and a sold-out item is for sale. Only a test on today's line shows it: `assert not can_order(0)`.
- Do: compare the commit that you tested on with the line of today. If it moved, bring it in and run the same required checks again. If your behavior changes because of it, that part needs a new review.
- The shared folder also holds the unfinished edits of other agents. So check each commit by itself, in a clean copy.
- Don't rewrite the history of a branch, such as with a rebase, while someone else works on it.
- What breaks: both changes were green, and the line is red.

**4. Every slice leaves the product working.**
- Why: others build on the line right away, and the next release is made from it.
- Do: land readers before writers. First land the code that accepts the old and the new record. Write the new record only when every running reader accepts it, and the version that you may go back to does too.
- An old record without the new field keeps the meaning that it always had.
- What breaks: an older copy reads a new record as something that it isn't.

**5. Unfinished behavior is off by default, and the flag sits where the effect happens.**
- Why: a screen isn't the only way in. A queued job or another caller can reach the same action.
- Do: check the flag on the server, right before the effect. Only a clear "on" opens the new behavior. When the setting is missing or can't be read, the new thing is closed, and everything else goes on.
- Switching it off stops new use. People who have already started keep their way to use it, change it and cancel it.
- A flag isn't permission. The server still checks whether this person may do this.
- What breaks: the button is gone, and the nightly job still creates boxes.

**6. Every flag has one reason, an owner and an end.**
- Why: each flag multiplies the products that can run. Two on-off flags make 4 combinations, and five make 32.

| Kind | Its one reason | When it ends |
| --- | --- | --- |
| **Release** | Install now, open later | Everyone who should have the feature has it |
| **Experiment** | Compare variants. The same person always gets the same one | The result is in. Agree on the measure and the stopping rule before the start |
| **Operations** | Let an operator stop something that fails or costs too much | It can stay, with an owner and a fallback that gets tested |
| **Permission** | Give people a different experience by membership or contract | It stays as long as the offer does. The access check is still separate |

- Do: test the settings that are live, the ones that you intend to switch to, the fallback, and the dangerous mixes. Everything on at once is only one combination.
- A flag that is set when the package is built needs a new package to change. One that is read while the product runs can change at any moment. For that kind, someone has to be able to tell which setting a process uses, who changed it, when it took effect, and how to get back. Restrict who may change it in production.
- Keep people's data out of flag names and out of the record of changes.
- What breaks: a release flag that people also use in outages. It has two jobs now, so nobody removes it.

**7. A broken line gets repaired first.**
- Why: everyone who starts now starts from something broken. They can't tell their own failure from yours.
- Do: when the cause is known and small, fix it. Otherwise revert. When other landed changes already depend on yours, a small repair is often safer, and a revert has to be checked together with them. Run the required checks on the result either way.
- One developer makes the repair: you, when your change broke it. Otherwise the project manager names somebody.
- Until the repair has passed on the line, keep two commits visible: the last good one and the current one. Work that depends on the broken part waits.
- What breaks: new work piles up on the broken part, and every further failure has more suspects.

**8. Fix the shared line first, then carry the fix to the release branch.**
- Why: a fix that only the release branch has is missing from the next release.
- Do: carry over the fix and its test, and nothing else (a backport, for example by cherry-pick). Run the checks there again. It is another program, and the fix may need something that only the line has.
- If only the older version has the fault, fix it there first. Then see what the line does, and bring the test over if it applies.
- Don't merge the whole older branch back to carry one fix.
- What breaks: the fault returns with the next release, or the fix lands cleanly on the branch and doesn't work there.

**9. Compare a replacement with the old version before the callers switch.**
- Why: the callers rely on what the old version does, also for records that you didn't think of. Both versions live on the shared line behind one interface, so this needs no long branch.
- Do: run both on the same inputs, old and incomplete records too. Keep effects out of it: build the message, and don't send it.
- Before you remove the old version, look for everyone who still needs it: running versions, callers, queued jobs, and the way back.
- What breaks: a customer is the first to see what the new version makes of an old record. Or the chooser stays, and two versions of the same thing live on.

**10. Remove the code first, and its setting last.**
- Why: an older version that you may go back to still reads the setting.
- Do: keep the setting until no version that reads it can come back.
- What breaks: you go back, and the older version doesn't find its setting.

## Steps

**Plan**
1. Start from the current line. Note the commit, and that its required checks passed.
2. Choose this slice. Write one sentence each: what changes, what must still hold, how to check it.
3. Say in which order readers and writers land.
4. Decide whether it needs a flag. See "Don't use it when". If it does, write its entry now (see "Hand over").
5. Look for open work on the same function or record. The project manager settles who lands first.

**Build**
1. Run the fast checks that cover the change while you work. Test the new path switched on. With the flag off, no test reaches it.
2. Get the review early, if a rule asks for one. Give the reviewer the reason, the limits, the commit that you tested on, and every result, the failed ones too.
3. Bring in what has landed since you started. Run the required checks on the result.
4. Commit this slice and nothing else. Check that commit in a clean copy.
5. Land it. Confirm that the required checks passed on the commit that landed. Delete the branch, if there was one.

**Hand over**
1. Name the commit that landed. The design engineer updates the context docs from it, never from the folder.
2. Give every flag an entry, which the design engineer keeps in the context docs until the code is gone:
   - its name and kind, such as `weekly_box_trial`, a release flag
   - its reason, who maintains it, and who decides to switch it
   - where it is checked, and what it leaves alone
   - what happens when it can't be read
   - which cases were tested: on, off, outside the group, setting missing
   - what ends it, and when someone looks at it again
3. Say which slice comes next, and what has to hold until then.
4. Read the updated context docs against that commit, and confirm them.

**Fix an older version** (steps 1 and 6 only with the access and the decision that the project gives you)
1. Restore service with the last version that works and can read today's data. If there is none, close the affected path and repair forward. Check the real path from start to end.
2. Show the fault on the shared line with a test. Fix it, check it and land it.
3. If the line holds nothing that has to wait, release from it. Otherwise cut a release branch from the tag of the version that has the fault, not from the older one that restored service. Work on it in a separate copy, because the shared folder stays on the line.
4. Carry over the fix and its test. Compare the branch with the tag. Nothing else may differ.
5. Run the new test on the branch. If the fix needs something that only the line has, find a safe equivalent, or ask for another way to release.
6. Tag the exact commit, and build the package once. Run the release checks on that package, and install it. Confirm the version and the flags that are really in use. A tag only names the code. Two builds from one tag can differ when a dependency has changed.
7. Delete the branch when its version has left production. Keep the tag, the package and the record.

**Remove a flag**
1. Confirm that nobody needs both behaviors anymore. The owner's decision starts this.
2. Look for users of the old path: supported versions, running processes, queued jobs, stored records.
3. Remove the old path, the check of the flag, the trial list, and the tests that only served the rollout. Keep the permanent rules, such as access and stock.
4. Release that, and confirm that every process runs it.
5. Delete the setting last (rule 10).

## Tests that prove it

| Case | What has to hold |
| --- | --- |
| Your change on today's line, with the flag on | It works with everything that has landed since |
| The flag off, through every way in: screen, other callers, queued jobs | The behavior from before, and none of the new effects |
| The flag on, for someone outside the group | They can't get in, by any way |
| The setting missing on one running process | The new thing is closed there, and the rest works |
| The flag switched off after someone has started | They can still use it, change it and cancel it |
| A provider that is down, for someone who has started | They get the agreed fallback, and lose nothing |
| An old record on the new code, and a new record on the older supported code | Both are read correctly |
| Two requests for the last item, one on the old path and one on the new | One wins, because both paths go through the same rule |
| The old and the new version of a replacement, on the same inputs | The same result, and nothing was sent |
| A job that was queued before the callers switched | It finishes once, and correctly |
| The test for an urgent fix, on the line and again on the release branch | It passes on both, and it fails without the fix |

## What a break looks like

| You see | What is wrong | What to do |
| --- | --- | --- |
| The merge is clean, and the new path crashes or answers wrongly | Something that you call has a new answer | Correct your assumption. Add the test of the combination, and get that part reviewed again |
| Every check is green, and the new path fails for the first group | The tests only ran with the flag off | Run them with the settings that you intend to switch to |
| The flag is off, and the new action still happens | The flag sits on the screen, not at the effect | Move it to the server, right before the effect. Keep the path for work that was already accepted |
| New records look like something else in an older version | The writer landed before every reader was ready | Stop writing the new form. Get the reader everywhere first |
| You went back, and the older version doesn't start or behaves oddly | It can't read the new data, or its setting is gone | Bring the setting back, or repair forward if the data is the reason |
| An old fault returns with a new release | The fix was only on the release branch | Land it on the shared line, with its test |
| The check never ran on the combination | Nothing is known | Repair the check, and run it. Don't land on the result from before |

## When to push back

Bring the proof to the architect, or to the project manager when it is about the plan.

- **This slice can't leave the product working.** Show which promise breaks between two landings. Ask for another cut, one controlled move, or an isolated branch.
- **The plan writes the new form too early.** Show the older version misreading a new record.
- **The plan has a flag where an installation would do.** Name its price: two paths to test, a setting to check, and a removal.
- **Someone wants to put the waiting slices into one large review.** It saves approvals, and makes the reviewer judge more at once.
- **A release flag is supposed to stay "for emergencies".** Propose a separate operations flag with a tested fallback.
- **The product rule itself is in doubt.** That is a design decision. It has to be settled before the code changes.
- **A required review is skipped because an agent wrote or checked the code.** Generated code isn't reviewed code.

## Watch for

- A trial group that is read as an experiment. It has no matching group to compare with.
- The same access rule copied into several flags, or flags that depend on each other. Simplify them.
- An experiment that is over, with its losing variant still in the code.
- A first group that never uses the new path, such as desktop users for a fix on phones. Nothing has been shown yet.
- A draft that was parked. Before you go on, check it against the design, the code and the tests of today.

## Done when

- The change is on the shared line, and the required checks passed on the commit that landed.
- The product works with every new thing switched off, and the tests also ran with it switched on.
- Every flag has its entry, with an owner and an end.
- No branch of yours is left without a reason.
- An urgent fix works in the live version, and the shared line has it too if it had the fault.
- A finished feature has no trial flag, no old path and no leftover setting.

## Then open

- `cache/practices/ci_cd.md`: for the package and the release checks.
- `cache/practices/release.md`: for going live and recovering.
- `subjects/changing_what_exists.md`: when others depend on what you change.
- `cache/principles/refactoring.md`: when a slice changes the structure and keeps the behavior.
- `cache/data/schema_evolution.md`: when stored records change their form.
- `agent_onboarding/default/engineer/skills/testing_discipline.md`: when you decide which tests a slice needs.
- `cache/practices/which_one_fits_release_frequency_and_control.md`: when changes wait for the release, not for the landing.
