# Find the cause: coding version

Purpose
- Find out why something goes wrong, and show it, before anybody repairs it

Use it when
- Something is wrong, and nobody knows why
- It happens only sometimes, such as a test that fails once in fifty runs
- It happens there, and not here
- It was fixed, and it's back. Or a restart helped, and nobody knows why
- A ticket asks why something happened

Don't use it when
- It's doing harm right now. Stop the harm first (`team_onboarding/default/software_development/general/team/incident_loop.md`), and save what that step would wipe out.
- The cause is shown, and only the repair is missing. Open `subjects/testing.md`, and start with a test that fails.
- It happened once, it's understood, and nothing would change. Write down which part failed.

What it looks like in code

When the same code gives different answers to the same input, something else goes in that nobody passes. Look for these first:

| Hidden input | What to look for |
| --- | --- |
| The clock | It's read inside a rule, or more than once for one decision |
| Order that nobody chose | A loop over a `set`, or over rows from a query without `ORDER BY` |
| Settings and shared values | A value at module level that is set at start-up, a cache that everybody shares |
| The surroundings | Time zone, language, an environment variable. For a job: its account, its folder, where its output goes |
| What it runs on | Versions and system (`cache/practices/the_same_everywhere.md`), or a supplier's test account (`cache/practices/a_place_to_try_it.md`). Compare both first |
| Live data | An object that loads more rows when somebody reads an attribute |
| Chance | A random choice that nobody writes down |

Here, pickup slots start at nine and at ten, and each one is open for an hour. So around ten, one of them is always open. Now and then, the first version of this code found none:

```python
from datetime import datetime, timedelta
from typing import Callable


def open_slots(starts: list[datetime], clock: Callable[[], datetime]) -> list[datetime]:
    now = clock()
    return [start for start in starts if start <= now < start + timedelta(hours=1)]


def test_one_slot_is_open_around_ten() -> None:
    nine, ten = datetime(2027, 3, 1, 9), datetime(2027, 3, 1, 10)
    times = iter([ten - timedelta(seconds=1), ten])
    assert open_slots([ten, nine], lambda: next(times)) == [nine]
```

The first version called `clock()` inside the loop, once for each slot. So one call could see two times, and that went wrong only when the hour changed in the middle of it. The test takes hold of the clock, and the first version failed it on every run.

Rules
- **Save first what will soon be gone.** That's the input that failed, the logs, the data as it is now, and the exact version. A restart or a second run can wipe out the only trace. When it hangs: `cache/slow_or_stuck/a_process_that_hangs.md`.
- **Follow one real case from what was owed to what arrived.** Look for it at every step. Search at the first one where it's missing or wrong. A step that says "done" speaks only for itself, and a green health check says nothing about the result.
- **Count every time that it happened, and not only the reports.** Use the history of the runs, or the data. Reports show only what somebody noticed, so you misjudge how often it happens and what it costs.
- **Compare the bad cases with similar good ones.** What is in both explains nothing. What is in every bad case and in no good one is a strong lead. It isn't the cause yet, because it can just come along with the real one.
- **Write down the rivals, and what each one predicts.** Look first where they differ. Your first story always fits, because you made it from the facts that you had. "The last release did it" is a rival too. It predicts that the old version works under the same conditions, so try that. Leave what spoke against each one on the ticket, or somebody brings it up again.
- **Make it happen on purpose, and then make it stop by changing one thing.** With two changes, you don't know which one counted. Use a clean copy of the commit that failed, away from the live system. Use made-up data, unless the real data may be copied. A try on the live system is a change to it, even at night. It needs the owner's yes, or a line in `live_system.md` that covers it.
- **Enough to cause it doesn't mean needed for it.** Your test shows that one input is enough. Try others. When they do the same, the fault is bigger than the report, and a repair for one input leaves the rest.
- **Ask what started it, and what kept it going.** A queue can stay stuck after the slow database that filled it is fast again. Then repairing the database doesn't free the queue.
- **Ask "why" at every link, and let the answers branch.** A single chain of whys can be true, and still drop half of the story. Ask also why it spread, why it lasted, and why nobody noticed.
- **Ask what made it possible, and not who did it.** "An agent made a mistake" isn't a cause. What let the mistake through is one. A name leads to a reminder, and a reminder changes nothing.
- **Say how sure each finding is.** "Seen", with the place. "Fits", when a rival would fit too. "Shown", when a test told them apart. "Open", with what would settle it. The next agent has only the ticket, and can't tell a guess from a fact.
- **Stop when knowing more wouldn't change what you do.** Go deeper when the harm is serious or the proof is thin. Write down what you left out, or the next one takes it for an oversight.

Six things get called "the cause". Each one needs another answer:

| What you found | What it's good for |
| --- | --- |
| What people saw | It tells you where to start. Repair nothing there |
| What set it off (trigger) | Usually the least useful place. Next time, something else sets it off |
| What made it possible (root cause) | The repair that stops this kind of failure |
| What made it worse | A limit on the harm |
| Why nobody noticed sooner | A check or an alarm |
| Why it lasted | A way to end it sooner, such as a note that the next one finds |

Steps
1. Save what will soon be gone.
2. Put one case in order. Each line has its time, and where you got it. When it happened and when somebody wrote it down are two times. Check that the clocks agree.
3. Count the cases, and compare the bad ones with the good ones.
4. Put the rivals on the ticket, with what speaks for and against each. Test where they differ.
5. Write a test that fails the way the real case did, with the same message or the same wrong result. When you can't read the code, as with a bought product, check its settings or its behavior against the condition that failed, and ask the supplier to repeat it. When it won't happen for you, write down what would settle it.
6. Look for the same weakness in other places. Tell the project manager about each one, even if nothing has failed there yet.
7. Hand over the cause with its proof, and not a repair. After an incident, the architect says what it becomes. For a bug in your own piece, one line for each step is enough. Then repair it.
8. When the repair has to wait, write a way around that somebody else can use: when it applies, who may do it, the steps, how to see that it worked, when to stop, what it costs, and who looks again on which day.

Tests that prove it

"Fixed" is four claims:

| Claim | What shows it |
| --- | --- |
| It's installed | The version that the running system reports, and not the merge |
| It was met again | The same situation has come up since. Count the chances, and not the quiet days |
| It held | Each time, the right result came out |
| Nothing else got worse | What worked before still works |

- A test that failed before the repair and passes after it is the clearest sign that you reached the cause.
- Set the number of chances before you see results. Take more when a wrong "fixed" would do harm, or when nobody is sure how it fails.
- For a fault that comes with load, a chance is a time with at least the load that failed.
- For a test that fails sometimes, a green run counts only when it met the condition that failed. So take hold of the hidden input first.

What a break looks like
- A test or a job gets a retry, and nobody knows what the retry hides.
- Two tickets hold the same note: "Ran it again, works now."
- The cause is a name, and the change is "be more careful".
- A handler catches every error, writes it where nobody looks, and the job reports "done".
- A user finds it before any check does.

When to push back
- The code does what the design says, and it goes wrong anyway. Show the test that passes and the case that fails. A new promise isn't a repair.
- The ticket wants one input repaired, and others do the same. Show a second one.
- The ticket wants a retry or a restart. Show what that would hide.

Watch for
- A log can leave cases out. Not in the log doesn't mean that it didn't happen.
- Your test shows that it can happen this way. It doesn't show that every old case did.
- Names and other private details stay off the ticket. In a public repository, so does a fault that somebody could use. Tell only the owner and the project manager.

Done when
- You can make it fail and make it stop. Or the ticket says what is open, and what would settle it.
- What set it off, what made it possible and why nobody noticed sooner each have their proof.
- The number of chances stands on the ticket before the repair goes out.

Then open
- `cache/incidents/which_one_fits_how_far_a_change_should_reach.md` when you plan the repair
- `working/push_back_on_a_design.md` when the design can't keep its own promise
- `subjects/errors_and_logs.md` when the code hid the failure
- `subjects/make_it_faster.md` when it works, and is too slow
- `cache/running/what_runs_out.md` when it stopped from one minute to the next
- `cache/concurrency/shared_state_in_threads.md` when it needs two at once, or `cache/storage/two_changes_at_once.md` in a database
- `cache/running/monitoring.md` when nobody noticed
- `cache/language_models/change_the_model.md` when a language model answers differently
- `cache/data/files_in_and_out.md` for odd letters or lost zeros
- `cache/incidents/repair_wrong_data.md` when it left wrong data behind
- `cache/data/times_and_time_zones.md` when it's off by an hour or a day
- `cache/data/money_and_currencies.md` when it's off by a cent, or a hundred times too high
