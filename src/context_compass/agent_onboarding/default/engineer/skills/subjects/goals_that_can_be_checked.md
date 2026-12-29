# Goals that can be checked: coding version

Purpose
- Turn a goal's measure into a test or an alarm that can really fail, and report honestly what it shows.

Use it when
- The design names a goal that your piece has to keep: a time limit, a share of good cases, or a "never".
- You're about to write "the goal is met".
- You change a timeout, a retry count, a limit or the threshold of an alarm.
- You put a new step or an outside call on a path that has a time limit.
- A check is red, and changing its number looks easier than fixing the code.

Don't use it when
- Nobody has agreed to a number yet. Ask the architect. Don't make one up.
- The pass mark belongs to one feature only, and the design names no goal for it. Put it in that feature's tests.

What it looks like in code
- Start from the list of what was due, not from the records. Try the unknown cases as good, then as bad. If that changes the answer, the answer is "can't tell".

```python
def count(due: set[str], waited: dict[str, float], limit: float) -> tuple[int, int, int]:
    """Return good, bad and unknown among everything that was due."""
    known = [waited[key] for key in due if key in waited]
    good = sum(1 for seconds in known if seconds <= limit)
    return good, len(known) - good, len(due) - len(known)


def share_verdict(good: int, bad: int, unknown: int, target: float) -> str:
    """Judge a share of good cases. An unknown case never turns into a pass."""
    due = good + bad + unknown
    if due and good / due >= target:
        return "pass"
    return "fail" if due and (good + unknown) / due < target else "can't tell"
```

- 1,000 pickup notices were due. 985 went out on time, 5 were late, and 10 have no record. Against 99% that's "can't tell", because the truth lies between 98.5% and 99.5%. Drop the 10, and 985 of 990 looks like a pass.
- A percentile loses its unknown cases quietly, because only finished requests have a time. The ones that people gave up on are usually the slow ones.

```python
import math


def percentile_verdict(seconds: list[float], unfinished: int, percent: int, limit: float) -> str:
    """Count the unfinished requests as instant, then as never done."""
    rank = math.ceil(percent * (len(seconds) + unfinished) / 100)
    if rank == 0:
        return "can't tell"
    best = sorted(seconds + [0.0] * unfinished)[rank - 1]
    worst = sorted(seconds + [math.inf] * unfinished)[rank - 1]
    if worst <= limit:
        return "pass"
    return "fail" if best > limit else "can't tell"
```

- For "never", one broken case is a fail. If there is none, a single case that wasn't checked makes it "can't tell".
- After the agreed time, an unknown case counts as bad. Otherwise the result never closes. Report how many there were. If no time was agreed, ask the architect before you count.
- Where nothing happens, as on a screen with today's prices, count good minutes out of all minutes in the agreed hours, and say what makes one bad. Where there are real cases, count those. A quiet minute weighs as much as a busy one.

Rules
When there's an architect, that role works by the same rules in the same words.

| Rule | Reason | What breaks without it |
| --- | --- | --- |
| 1. **Every goal can fail.** You can name the result that would show it isn't met. | A check that can't fail stays green while the goal is broken | A load test reports numbers and has no pass mark |
| 2. **"Never" is not a percentage.** One case breaks it, and no gain in another goal pays for it. | It was promised for each case | "99.99% correct" hides the seat that was sold twice |
| 3. **An average is not a promise to a person.** Use a share of good cases or a percentile. | The one who waited isn't consoled by the others | The average says 0.8 seconds, and one in a hundred waits a minute |
| 4. **Decide which cases count before you see the results.** Then count every case that was due. | Afterward every bad case looks like an exception, and failed ones drop out by themselves | The figure gets better during an outage |
| 5. **A missing record is unknown, not good.** It never turns into a pass. | Otherwise the system looks better the less it records | A scan that didn't run counts as "nothing found" |
| 6. **Measure where the user feels it.** If you can't, write the gap down. | The server's clock misses a slow connection. Limits for each part miss the time between the parts | Every part passes, and the user waits too long |
| 7. **A result holds only for the conditions it was measured in.** | Load, data and outages change the answer | A quiet test gets reported as proof for the rush hour |
| 8. **Only the owner changes a goal's number.** Loosening the check is changing the number. | You decide how it's measured. The owner decides how good is good enough | The pass mark moves in the same commit as the code that missed it |

Steps

Plan
1. For each goal that the piece touches, write down the event, the conditions, the measure and who agreed to it. If one is missing, ask the architect before you build.
2. Choose the check (a fitness function):
   - A test on every change, when you can cause the event yourself. It stops a bad change before release.
   - An alarm on the live system, for real load, real data and other people's outages. It sees a problem only once it has started. Set its target (the service level objective, SLO) a bit tighter than the goal, so that there's time to react.
   - A review when it happens, for a goal about change, such as "a new product type without code".
   - A check by hand, when a machine can't judge it. Write down the steps and the pass mark, and keep what was seen.
   - For a "never" goal, use both a test and a regular scan of the live data. They only watch. What prevents it is the rule itself, such as a constraint in the database.
3. Write down where the measuring starts and stops, which cases count, the pass mark, when the check runs, and what happens when it fails (hold the release, raise the alarm, or open a ticket). Keep the cases, the result of each, and the version of the pass mark as evidence.

Build

4. Record the start of every case, so that you can count the ones that never finish.
5. Cause the event that the goal names. For "two at the same moment", send two at once to the real database engine, many times over. Each time, exactly one may succeed.
6. Put the goal's name in a comment beside every timeout, retry count and limit that serves it.

Hand over

7. Report good, bad and unknown apart, with the conditions. After "can't tell", find out what happened to the unknown ones.
8. Answer two questions apart. Is it outside the pass mark (a breach)? Is it worse than before (a regression)? A change can pass and still use up most of the room. Another can fail because of something that was already broken.

Tests that prove it
- Each check gets a known-bad case that it must reject, and a known-good one that it must accept. Run both whenever the check changes. If you can, let another agent choose the bad ones, because whoever wrote the check misses the same thing twice.
- Two goals that pull against each other get judged on the same run, as two results. One blended score lets a fast system that sells a seat twice look good.
- A time limit across several parts gets measured from end to end. The limits for each part only show where the time goes.
- For a goal about an outage, switch the outside system off in the test environment, and see whether the alarm goes off.
- For "worse than before", run the old version several times first. Only a difference that's larger than the ones between those runs counts.

What a break looks like
- People complain, and the check is green. Look at which cases it counts, and where its clock starts.
- The design names a rule for a goal, and the goal has no check. That's how a rule that was "coming later" stays missing.
- A timeout of 30 seconds "because that's the default", or an alarm with a number that nobody can explain.

When to push back
- No result could break the goal, or a "never" is written as a percentage. Ask for the case that would break it.
- This design can't meet the number. Show the measurement, its conditions, and where the time goes. Then the architect changes the design, or the owner changes the number.
- Two goals can't both hold. Show both results from one run, so that the owner can choose.

Watch for
- Few cases. With 120 a day, the 95th percentile rests on the six slowest. Add a probe, an artificial request every few minutes, and keep it out of the real data.
- A measure that no longer follows the promise. "The carrier accepted it" isn't "the customer got it". Change how you measure, and first run the old and the new way side by side on the same cases.
- What the check can't see. A check on imports misses code that writes to another part's tables directly. Name the blind spot, and cover it with a second check.
- Two clocks on two machines. Use one clock, or state the margin.
- A pass mark that depends on the situation, such as opening hours. Settle how it's chosen before the run.
- Numbers that belong together, such as the retries and the alarm. If you change one, check the other.
- A goal that can't be met for now. Keep the number, and ask for an exception. The owner grants it with a scope, a reason, an end date that the build enforces, and a check that covers the gap.
- Removing a check because it fails often. Either it's right and the system needs fixing, or it's wrong and the check does.

Done when
- You've seen each check fail.
- The cases come from what was due, not from the records.
- Your report shows good, bad, unknown and the conditions.
- No number changed without the owner.

Then open
- `subjects/rules_that_must_never_break.md` for a "never" goal.
- `agent_onboarding/default/engineer/skills/testing_discipline.md` for the tests themselves.
- `subjects/what_happens_when_it_fails.md` for a goal about an outage.
- `cache/failure/watching_and_changing.md` to watch the live system.
- `cache/judging/evolutionary_architecture.md` when such checks should guard the design in every build.
- `cache/language_models/test_a_models_answers.md` when a language model writes the answers, and no two runs are the same.
