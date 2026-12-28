# Read a change: coding version

Purpose
- Find the mistake that its builder and a green test run can't see

Use it when
- The build loop gives you the turn to read a piece that another developer built, because a mistake in it would be expensive
- Somebody asks "Can you look over this? It's 900 lines", or "All tests are green, but is it right?"
- A commit says "simplify", "tidy" or "refactor", and touches something that people rely on
- Your own change came back with a remark, and you think that the remark is wrong

Don't use it when
- You built it yourself. You would read what you meant, and not what is there.
- It's a small, familiar edit, and a mistake in it would be cheap. A quick look and the shared checks are enough.
- The code does what the design says, and you doubt the design. That's a pushback, and not a finding.

What it looks like in code

The commit says "simplify lookup", and all tests pass:

```python
PRICES = {"letter": 120, "parcel": 490}  # in cents

def price_before(size: str) -> int:
    if size not in PRICES:
        raise ValueError("we don't ship this size")
    return PRICES[size]

def price_after(size: str) -> int:
    return PRICES[size]
```

Run both on the same cases, with the refusals among them:

```python
from typing import Callable

def ending(price: Callable[[str], int], size: str) -> tuple[str, str]:
    try:
        return "returned", str(price(size))
    except (ValueError, LookupError) as error:
        return "refused", type(error).__name__

def changed(cases: list[str]) -> list[str]:
    return [case for case in cases if ending(price_before, case) != ending(price_after, case)]
```

- `changed(["letter", "parcel", "pallet", ""])` gives `["pallet", ""]`. The tests only try the first two.
- The order page catches `ValueError` to say "We don't ship this size". Now a `KeyError` reaches it, and it crashes.
- Written as a finding: "With the size 'pallet', the lookup now raises KeyError. The order page only catches ValueError, so the customer sees a crash. The design promises 'We don't ship this size'."

Rules
- **Take the rule and the examples first, and the code after them.** Write down what has to come out before you look. The builder may have misread the rule, and then the code and its tests share the misreading. Whoever starts with the code picks it up too.
- **Judge by the paths that the change touches, not by its title.** "Simplify" says what somebody meant. What counts is everything on the way that decides, shows, saves or sends something, with its libraries and settings. When the builder can't show that the change stays off such a path, treat it as if it were on it.
- **One commit, one hat.** It changes the structure or the behavior, not both. When only the structure changes, every expected result stays as it was, so a surprise sticks out. When both are mixed, the behavior moves into a change of its own.
- **Only a change in the design changes an expected result.** When the expected result in a test moved together with the code, ask which line of the design moved. If none did, the test was fitted to the code, and it hides the break.
- **Compare how the old and the new version refuse.** Tests mostly try what works. Look for another error type, another order of checks or results, and another form of a saved record. Code that you don't see relies on the old one.
- **Reading and running show different things. Do both.** Reading finds the route that leaves out the check. Running shows what the parts do together, with the settings of that run. "All tests pass" is a claim until you know the commit, the command and what was skipped.
- **A finding is a case: what goes in, what comes out, and what the design says.** Without one it's an opinion, and nobody can prove it or repair it. Two agents who agree have shown nothing when both started from the same words and the same tests.
- **Say what you couldn't check.** "Looks good" sounds as if you had checked everything. What nobody has evidence for is open. It isn't a small risk.
- **You recommend. You don't accept the risk.** That's for whoever answers for the promise. And when a rule asks for an independent person, an agent doesn't take their place.

Steps
1. Take the exact commit, in a clean copy. The shared folder can hold changes that the commit doesn't.
2. Read the design patch, the design entry, the ticket and the plan. Write down what has to come out in the ordinary case, exactly at each limit, and for each refusal. Add a case that the ticket doesn't have. Where the design gives no answer, ask the architect. Don't take it from the code.
3. List what the change touches: routes, saved data, messages, settings, libraries. What the plan doesn't mention is your first question.
4. Read the tests. Then break the code on purpose in your copy, such as by taking the check out. A test has to turn red.
5. Read the code, one commit at a time, with the table below.
6. Run the tests and your own cases on the old and the new version, with made-up data.
7. Write on the ticket: the commit, what you read, what you ran, each finding, what you couldn't check, and what you recommend. Harm comes first, such as a leak or a wrong result. Then a rule with two homes, or without a test. Structure comes last, and can be a change of its own. One exception: in a public repository, a fault that somebody could use never stands on a ticket. Tell the owner and the project manager directly.

When it's too large to follow, don't skim it. Ask for pieces that each work by themselves, or say which part you have read.

What a break looks like

| You see | What it can hide |
| --- | --- |
| An import, a script or a staff tool that writes to the table itself | It goes around the rule that the screen keeps |
| A second way to the same private data | It has no check, or leaves no trace |
| A check, and then a save, with nothing that ties them together | Two people at once both pass the check |
| Tests for one of two separate limits, such as the driver and the van | The other limit was forgotten |
| A record that gets changed, and nobody asks which state it's in | A canceled order gets shipped |
| A caught error that is written down somewhere, and then "completed" | A failure that nobody hears |
| A test that gets its expected result from the code that it tests | Both make the same mistake |
| A stand-in (a test double) that gives the answer, and a test that checks only the reply | Nothing was saved |
| A stand-in that turns a timeout into "failed" | It may have gone through |
| A rule, a message or a word that now means something else than in the design | A design change that nobody agreed to |
| A new name for a route, a message field or a file | Links and messages that are already out carry the old one |
| A column that is dropped or made required, in the same change as the code | The version that's still running needs the old form |
| A column that is dropped, and a similar one that is added | It was meant as a new name, and the data is gone |
| An old migration that was edited | Where it has already run, the edit never arrives |
| A private field in a new message, export, log or cache | A leak |
| A new counter, copy or cache | One path updates it, and another one doesn't |
| "Faster", without a measurement | Other answers, or a gain that nobody feels |
| A new interface with one implementation, and the design doesn't ask for it | A need that nobody has yet |
| A rule in the design without a test | Nobody knows whether it holds. That's a finding too |

When to push back
- The remark on your change is wrong. Show a case that both of you can run, and the line in the design that asks for it. Don't change right code to get rid of a remark.
- You two read the same rule differently. Then neither of you decides. The architect says what the design means, and the owner says what was promised.
- The remark is about something that the design leaves free, such as the style or the name of a test. That isn't a finding.

Watch for
- A mistake that's in the live version too. When it does harm now, that comes before the reading (`team_onboarding/default/software_development/general/team/incident_loop.md`).
- What was there before the change: open orders, waiting messages, old records. Run one of each through the new code.
- The way back. When the version before can't read what this one saves, going back isn't safe after the first save. Say so on the ticket.
- A tool that finds nothing. It only knows what somebody has put into it. Its questions help, and its silence proves nothing.
- Names. A word that the business doesn't use is worth a remark. Other names can wait.

Done when
- You wrote down the expected results before you opened the code.
- Every path that the change touches has been read, or stands on the list of what hasn't.
- Each finding has a case, and the ticket names the commit that you read and ran.
- With a finding, the builder has the turn again, and the ticket says whether you need to see the repair. For a missing test, name the mistake that it has to notice. Then you usually don't. Without a finding, it goes to the design engineer.

Then open
- `subjects/testing.md` when a test can't fail, or a rule has none
- `subjects/rules_that_must_never_break.md` when two can act at once
- `subjects/security.md` when private data, rights or money are on the path
- `subjects/errors_and_logs.md` when errors get caught
- `cache/data/schema_evolution.md` when saved data changes its form
- `cache/principles/refactoring.md` when only the structure should have changed
- `cache/contracts/api_design.md` when others use what gets a new name
- `working/push_back_on_a_design.md` when the design itself is wrong
