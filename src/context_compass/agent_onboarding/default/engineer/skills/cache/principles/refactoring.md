# Refactoring: coding version

Purpose
- Change the structure of code in small, safe steps, without changing what it does.

Use it when
- A change is coming, and the shape of the code makes it hard.
- You have to change code that you can't follow.
- The same rule stands in two places, or one new case means edits in several.
- A feature works, and its code could be clearer for the next reader.
- A ticket says "clean up", "tidy", "simplify" or "restructure".

## Don't use it when

- The change in front of you is already easy. Make it.
- Nobody changes this code. A mess costs something only when somebody has to work in it.
- Nobody can say what the code should do. Then there's no behavior to keep. Ask the architect to work out first what it promises.
- The behavior itself is wrong: two people get the same seat, an amount is off, a record gets lost. That's a fix, and it starts with a failing test. A refactoring can only prepare the place for it.
- A demo or a deadline is tomorrow. Deliver first, refactor after it, and write that on the ticket.
- A rewrite fits better: nobody wants the old behavior anymore, the platform has to change anyway, or no small step is safe and no test can be written. Then call it a rewrite, and plan its risk. Keep the old tests wherever the behavior stays, and move the callers step by step.

## What it looks like in code

It's a row of small commits. Each one names one refactoring and leaves the system working. None of them changes what a test expects. The change that you prepared for comes after them, in its own commit, with its own tests.

**Example of preparatory refactoring:** shape the code for a change first, and the change itself gets small. A parcel service adds delivery to a locker, which needs no signature. Today the route planner looks up which proof each delivery type needs.

| Step | Hat | Change | Proof |
| --- | --- | --- | --- |
| 1 | Refactoring | Move Function: choosing the proof moves from the route planner to the delivery type, which has the facts | The recorded cases give the same results |
| 2 | Refactoring | Move Field: each delivery type holds the proofs that it accepts. The lookup table is inlined and deleted | The same cases, the same results |
| 3 | Adding function | Locker delivery: a type that needs no signature | New tests, first red and then green. The recorded cases still give the same results |

Steps 1 and 2 keep every promise, so nobody has to decide anything. Step 3 is a new rule. The design has to say it before you start that step.

**Smells and first moves.** A smell is a sign in the code that often points to a deeper problem, but not always. Use the standard names in plans, commits and reviews.

| Smell | What you notice | First moves | Check first |
| --- | --- | --- | --- |
| Mysterious Name | The name doesn't say what it does or holds | Change Function Declaration, Rename Variable | If no good name comes to mind, the design may have the problem |
| Duplicated Code | The same structure in several places | Slide Statements to bring it together, then Extract Function | Does a promise break when the copies drift apart? See the rules |
| Long Function | Blocks that need a comment to explain them | Extract Function for each block | Your role's guideline is about 50 to 60 lines of code. Is the body far from what the name says? |
| Long Parameter List | Many arguments, or a flag that selects behavior | Introduce Parameter Object, Remove Flag Argument | Do all callers live in your code base? Then change them in the same commit |
| Data Clumps | The same few values travel together | Introduce Parameter Object, Extract Class | Take one away. If the others lose their meaning, they're one object |
| Primitive Obsession | A string or a number stands for an idea, such as money or a period | Replace Primitive with Object | Leave it when one module uses it and no coming change needs more |
| Repeated Switches | The same condition in several places | The lightest structure that removes it. See the rules | A single switch is fine |
| Global Data, Mutable Data | Any code can change it | Encapsulate Variable, then narrow who can reach it | A value that is set once and never changes is safe |
| Divergent Change | One module changes for unrelated reasons | Split Phase, Extract Class, Move Function | Which requests changed it? Read the history |
| Shotgun Surgery | One change needs small edits in many modules | Move Function and Move Field into one home. Inline badly cut pieces first | Which decision do all of these files know? |
| Feature Envy | A function works mostly with another module's data | Move Function. Extract the envious part first | Some patterns keep the two apart on purpose, such as Strategy and Visitor |
| Message Chains | `order.customer.address.zone` | Extract Function and Move Function, to push the work down the chain | Hiding every step makes a Middle Man, a class that only forwards |
| Data Class | Other code works on its fields in detail | Move Function into it | A record that carries the result of one step to the next is fine |
| Refused Bequest | A subclass doesn't want what it inherits | Replace Subclass with Delegate | Usually too faint to act on. Act when it refuses the parent's interface |
| Lazy Element, Speculative Generality | Structure that does no work, often built for later | Inline Function, Inline Class, Remove Dead Code | Do only tests use it? Then nothing needs it |
| Comments | A comment says what a block does | Extract Function when the block is a step of its own. The comment moves along, or into the docstring | Never delete a comment. When it's wrong, correct it |

The table leaves out the smells that need no special check: Large Class, Temporary Field, Insider Trading, Loops, and Alternative Classes with Different Interfaces.

**Toward a pattern.** Go only as far as the smell needs, and stop when it's gone. A pattern that no longer pays can be taken out again, with Inline Class or Collapse Hierarchy.

| What you see | Go toward | Stop earlier when |
| --- | --- | --- |
| A condition picks one of several calculations | Strategy | A table of functions removes the condition. Go on to classes when several operations vary together |
| Conditions control which state may follow which | State | One short function guards a few simple transitions |
| A condition picks the action for each request | Command | There are only two actions |
| Several places check for the same missing or special value | Special Case: an object that behaves correctly for that value | Only one place checks for it |
| Two subclasses do similar steps in the same order | Template Method | There are no such subclasses. Don't create them for the pattern |

## Rules

**What makes it a refactoring**

1. **Keep the observable behavior the same after every step.** That's everything that someone outside the code can see: answers, messages, stored records and logs, the order of results, later effects on other people's records, and errors that callers can act on. Speed counts where the design promises a number. If you don't know whether something counts, ask the architect. Why: everyone else goes on as if nothing had changed. Without it, a caller that catches one error crashes on another.
2. **Wear one hat at a time.** Under the refactoring hat, no test expectation changes. Under the adding-function hat, you add or change expectations, and each change matches a decision in the design or on the ticket. Change hats as often as the work needs, but not inside one commit. Why: the hat tells a reviewer what to check. Without it, a changed promise hides between moved lines.
3. **Refactor only while the tests pass, and only where they reach.** Where they don't reach, add a test or record today's results first. Why: only a test can tell whether you moved something or changed it. Without it, a broken promise goes out under the name of a cleanup.
4. **Take small steps, and undo a step that fails.** If the tests stay red for more than a few minutes, go back to green and look for a smaller step. Why: the mistake is in the last small thing that you did. Without it, you stack fixes on a broken step, and take some of them out again later.
5. **Put one refactoring in one commit, under its standard name.** The name is a promise. "Extract Function" says that lines moved into a new function and a call took their place, and nothing else. Moving an if-chain into a function is Extract Function. Turning that chain into a table is Substitute Algorithm. So that's two commits. Why: a diff that shows more than its name promises is where changes in behavior hide.

**What to refactor, and how far**

6. **Find the problem behind the smell before you touch it.** Write down the place, the evidence, the problem that you suspect, the refactorings to try, and a decision with its reason. "Leave it" is a valid decision. Your role's guideline on length says when to look, and the meaning says where to cut. Why: a smell is a sign, not a verdict. Without it, code changes because a rule fired, and nobody can say what got better.
7. **Spend the effort where the changes land.** Before a large cleanup, count: the extra work that the mess adds to one change, times the agreed changes that will meet it. Clean up first when that's more than the cleanup costs. Why: a mess charges its interest only when somebody works in it. Without it, stable modules get polished, and the one that changes every week stays tangled.
8. **Unify copies that guard one promise at the second copy. Let other copies wait for the third.** Ask: if the copies drift apart, does a promise break? If it does, unify them now. Why: one forgotten edit, and the rule holds on one route only. If nothing breaks, leave two copies alone. Why: two copies show what's the same, and not yet what varies. At the third copy, extract small named pieces that the callers put together. Without the wait, you get one shared function with a flag for each caller.
9. **Use the lightest structure that removes the smell:**

| The cases differ | Refactoring | In code |
| --- | --- | --- |
| Only in data: a price, a limit, a sentence | Replace Primitive with Object | One small class, with one instance for each case |
| In one calculation, with no state of their own | Replace Conditional with Polymorphism, in its lightest form | A table from the case to a function |
| In several behaviors | Replace Type Code with Subclasses, then Replace Conditional with Polymorphism | One class for each case |

   Why: classes that only override constants are a smell of their own, the Lazy Element. Without it, the next reader goes through three classes that say what one table could say.
10. **Make the next change easy. Don't build it early.** This holds even when the change is already planned (YAGNI, "You Aren't Gonna Need It"). It covers fields, parameters and interfaces too. Why: building early costs the work, the delay of other work, more weight in every change until then, and a repair when you learn more. To decide, picture the refactoring that would add it later. Often that costs little more. Note the idea on the ticket, with what would reopen it. Cheap preparation is fine when it adds almost no complexity, such as one table for all messages to customers.
11. **Stop when the change in front of you is easy and the code that you touched is clear.** Note other ideas on the ticket, and look at them before you call the work done. Why: refactoring isn't free. Without it, one improvement leads to the next, and the task that you started doesn't get finished.

**What others depend on**

12. **Put data behind functions before you change its shape** (Encapsulate Variable, Encapsulate Record). Find everyone who reads it directly, and move them to the functions first. Why: then every reader goes through code that you control. Without it, a reader that you didn't know about breaks.
13. **Put the new structure next to the old one, move the callers one at a time, then delete the old one.** Why: the system works after every step, and you can stop at any of them. Without it, all callers can break at the same moment.
14. **Change a published interface in three phases** (Parallel Change). Published means that code or people outside your code base use it: links in messages that are already sent, reply codes, file and log formats, another team's calls. A public method that only your own code calls isn't published. Change its name or its parameters together with all its callers. For anything bigger, use rule 13. Why: you can't update the others in your commit. Without it, the link in yesterday's message stops working.
    - Expand: the old form and the new one both work.
    - Migrate: callers move to the new form. When people will see something new, that needs a decision first.
    - Contract: remove the old form once evidence shows that nobody uses it. For links, every old one has expired. For callers, the logs show no call in the old form for an agreed time. For an installed app, the oldest supported version uses the new form. A date alone isn't evidence.

## What has to stay

This is for taking something out, such as a layer, a wrapper or an interface. The code gets shorter, and what it did for its callers stays.

- **Judge a piece by what its callers would lose, and not by its length.** Follow a real call through it, with its wiring, from every way in: pages, jobs, exports, scripts, old versions of the app. Then follow one that gets refused, and one that comes in twice. Why: a method of one line can hold the only permission check on that path. Without it, the check goes along with the class, and the tests of what is allowed stay green.
- **Give every duty a new home before the piece goes.** Why: every way in still has to keep these promises, from the first call on.

| What it may carry | What happens when it goes along |
| --- | --- |
| The permission check | Somebody reads or changes what isn't theirs |
| The log | Nobody can say afterward who saw it |
| The choice of fields | A private field reaches a page or an export |
| The guard: a version check or a lock at the write | Two people get the last one |
| The request keys, which make a repeat safe | A double click, or a retry on the next day, does it twice |
| The order of effects: save first, then tell others | A message goes out, and nothing was saved |
| What an answer means, such as "refused", "not available" or "as of 8:30" | A failure looks like an empty list |
| What is still open: stored records, waiting messages, links that are sent | Yesterday's link leads nowhere |
| The facts behind a past decision | Nobody can say why a refund was refused last spring |

- **Take it to the architect when the design names the piece, or when a promise would change.** Why: then it isn't a simplification. Others may have built on it, and you can't see all of them.

## Steps

**Plan, on the design ticket**
1. Name the target: the smell that you remove, or the change that you prepare for.
2. Read the code for smells, and write down one row for each. Most of the value is in the last column:

| Where | Smell | Evidence | Problem that you suspect | Try | Decision |
| --- | --- | --- | --- | --- | --- |
| `plan_route`, `print_label` | Duplicated Code | The same test for the delivery zone stands in both | One rule has two copies | Extract Function, then Move Function | Now. If they drift apart, a parcel goes to a zone that its label doesn't show |
| `weight` | Primitive Obsession | A bare number of grams | A caller could pass kilograms | Replace Primitive with Object | Leave it. One module uses it. Come back when a second one does |

3. Find out who depends on the code: callers, stored data, links, messages, other systems.
4. Run the tests. Say which cases you have to record first.
5. Write the steps, with one hat and one proof for each, as in the example of the locker delivery.
6. Check whether the design has to change first:

| What you find or need | What happens |
| --- | --- |
| A refactoring inside one part that keeps every promise | The design stays as it is. Tell the design engineer which names, functions and files move, because the context docs name them |
| The code has left the design, for example with a copy of a rule outside the part that owns it | Report it, and repair the code. Nobody rewrites the design to make the code look right |
| An interface between parts has to change, or a rule has to move to another part | The design changes first. Take it to the architect |
| A feature that changes a promise, with a refactoring before it | The refactoring needs no decision. The feature needs one before its first step |

**Build**
1. Start green.
2. Do one refactoring. Use an automated one when your tools have it.
3. Run the tests that reach this code, after an automated refactoring too. Such tools ask you to choose, and a wrong choice changes behavior. The whole suite runs once, on the commit that you hand over.
4. Green: commit under the name of the refactoring. Red: undo, and find a smaller step.
5. Go on until you reach the target, or until the next improvement isn't worth its time.
6. Change hats. Write the tests for the new behavior, see them fail, and make the change.
7. When it works, refactor the new code until the next reader can follow it.

Sometimes you can't get to the new design by moving code. Then write the replacement with its own tests first. Run the old code's tests against it, and swap it in (reimplement and replace).

**Hand over**
- The commits in order, each with its hat.
- The recorded cases, and that their results are the same.
- The names, functions and files that moved.
- The smells that you left, each with the reason and with what would bring you back to it.
- The places where the code had left the design.
- Old forms that still exist, and what has to be true before they can go.

## Tests that prove it

1. **The existing tests pass, and no expectation changed.**
2. **Recorded cases give the same results.** Run the old code on a set of cases before the first step, and keep the results. Compare after each step. Choose cases that reach every path you'll touch, and include the ones that get refused. The record says nothing about a case that isn't in it.
3. **A bug that you plant on purpose turns the tests red.** Try this before the first step, in the lines that you're about to change. If the tests stay green, add some first.

This compares the old code with the new one, errors included:

```python
from typing import Callable

def outcome(function: Callable[[str], object], case: str) -> tuple[str, object]:
    """Return what a caller would see: the value, or the type of the error."""
    try:
        return ("returned", function(case))
    except (ValueError, LookupError) as error:  # the errors that callers can meet here
        return ("raised", type(error).__name__)

def differences(old: Callable[[str], object], new: Callable[[str], object], cases: list[str]) -> list[str]:
    """Return the cases in which the new code behaves differently."""
    return [case for case in cases if outcome(old, case) != outcome(new, case)]
```

Here an if-chain became a table:

```python
PRICES = {"standard": 500, "express": 900}

def price_before(service: str) -> int:
    if service == "standard":
        return 500
    if service == "express":
        return 900
    raise ValueError(f"Unknown service: {service}")

def price_after(service: str) -> int:
    if service not in PRICES:  # the guard keeps the error that callers already handle
        raise ValueError(f"Unknown service: {service}")
    return PRICES[service]
```

`differences(price_before, price_after, ["standard", "express", "drone"])` is empty. Take out the guard as a "simplification", and it returns `["drone"]`. The table then raises `KeyError`, and a page that catches `ValueError` crashes. Tests of the two known services stay green.

These details change by accident:

| Detail | How it happens |
| --- | --- |
| The type of an error | A guard goes, and the lookup raises its own error |
| The order of checks | The check for unknown input moves behind another check. The caller gets a different refusal |
| The order of results | A new search returns another match first, and people see a different choice |
| The shape of stored records and logs | A field gets dropped or moved. When a record has to be kept, any change to its shape is a change in behavior |
| Who can see what | A hidden field can suddenly be reached. No test fails, so look for it |

Where the design promises a speed, measure it before and after. Elsewhere, don't refuse a small function because a call costs time. That cost is small in modern languages.

## What a break looks like

| Sign | What happened | What to do |
| --- | --- | --- |
| A commit called "refactor" or "tidy" changes what a test expects | Two hats in one commit | Split it. The new behavior needs a decision, so take it to the architect |
| The tests are red, and the fixes go forward | The step was too large | Go back to green. Find smaller steps |
| "Simplify lookup" removes a check, and all tests pass | The error changed, and no test looks at it | Put the check back. Add the refused cases to the record |
| A rename touches a link, a message format, a file layout, or a function that outside code calls | A published interface got treated as an internal one | Three phases: expand, migrate, contract |
| A new interface or base class has one implementation, "for later" | Speculative Generality | Remove it |
| The system is broken for days, "because we're refactoring" | It's a restructuring or a rewrite | Cut it into steps that each work, or call it what it is and plan its risk |
| A pattern appears, and the code never had the problem that it solves | The pattern became the goal | Inline it again |
| "Refactor" tickets pile up on the list | Everyday work leaves a mess behind | Clean up as part of each change. Plan separate work only for a real knot |
| A race or wrong data is filed as "needs refactoring" | A defect got mistaken for a smell | A failing test first, then the fix. Refactor before it if that gives the fix one place to go |

## When to push back

| The design or the plan | Your proof |
| --- | --- |
| Asks for a cleanup and a new rule in one piece | The two lists: tests that stay as they are, and tests that have to change |
| Wants structure for a need that nobody has yet | The small refactoring that would add it later |
| Wants code cleaned up that nobody changes | The history of that code, next to the module that changes all the time |
| Asks for a rewrite, and small steps can get there | The first steps, each with its test |
| Asks for a refactoring, and nobody can say what the code should do | The cases for which you can't name the right answer |
| Leaves no time for tests, in code that no test reaches | A bug that you planted, and that no test caught |
| Renames something in place that others use | Who still uses the old form, such as links that are already sent |
| Gives the same rule to two parts | Both copies, and a change that would make them disagree |

## Watch for

- **Large diffs.** They cost you little and are hard to review. Give each commit one hat, and let the recorded cases speak for it. A description like "no change in behavior" proves nothing.
- **Marker values.** A stored text such as "locker" in place of a real signature is fine while one place checks for it. When several places start to test for it, introduce a Special Case.
- **Code that you only half understand.** Refactoring helps you to understand code. But restructure only what you really understand, or get the answer first from someone who does.
- **Code that runs at the same time.** The standard refactorings weren't made with concurrent or distributed code in mind. A green run says little about it, unless a test really has two writers at once.
- **Other services.** Moving a boundary inside one deployable unit is ordinary refactoring. Between services it's much harder.
- **Branches that live long.** Every refactoring makes their merge harder. Merge small pieces, and merge often.
- **Two names for one move.** Extract Method is now Extract Function. Replace Type Code with Class is now Replace Primitive with Object. Introduce Null Object is now Introduce Special Case. Use the newer names, with the older one beside it when the design uses that.

## Done when

- No test expectation changed in a refactoring commit.
- The recorded cases give the same results, with the refused ones among them.
- Each commit has one hat, and its name says all that the diff shows.
- The change that you prepared for is easy now, or already done under the other hat.
- No old structure is left beside the new one, or the ticket says what has to be true before it goes.
- No structure was added for a need that nobody has yet.
- The design engineer has the list of what moved.

## Then open

- `cache/principles/solid.md`: you need to know what better structure looks like
- `cache/principles/grasp.md`: you're looking for the right home for a function
- `cache/principles/which_one_fits_duplication_and_coupling.md`: you aren't sure whether two copies are the same rule
- `cache/objects/which_one_fits_when_an_object_pattern_earns_its_place.md`: a condition seems to call for a pattern
- `agent_onboarding/default/engineer/skills/testing_discipline.md`: no test reaches the code that you're about to change
- `cache/construction/test_driven.md`: the tests come first, and refactoring closes each round
- `subjects/changing_what_exists.md`: the change is larger than one part, or others depend on it
- `cache/judging/conformance.md`: the code has left the design in more than one place
