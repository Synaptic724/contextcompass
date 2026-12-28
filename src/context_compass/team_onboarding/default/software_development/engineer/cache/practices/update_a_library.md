# Update a library: coding version

Purpose
- Bring in a new version of somebody else's code without a surprise for the people who use yours.

Use it when
- A library or package that the project uses has a new version, or gets none any more.
- A bot proposes updates, or a scanner reports a weakness in a package.
- Since an update, something looks different, such as a time or a price.

Don't use it when
- You can show that the library touches nothing that people get, such as a tool that only formats the code. Update it, run the tests, let another agent read the change (`subjects/read_a_change.md`), and name it in the release. That's enough.
- The library is new here. Open `cache/practices/secure_development.md`. When everything will rest on it, `cache/existing/which_one_fits_choosing_a_technology.md` comes first. Whether you may use it at all is in `cache/risk/licenses_of_free_code.md`.
- It does harm right now. Stop that first, with `team_onboarding/default/software_development/general/team/incident_loop.md`.
- It's your own package, and others install it. Open `cache/contracts/a_package_for_others.md`.
- It's a language model that changes, and not a library. Open `cache/language_models/change_the_model.md`.

What it looks like in code
- A test runs in the time zone of whoever starts it, and the live server may run in another one. A process reads its time zone when it starts. So give each zone a process of its own. `pickup_text` is the shop's own function, and it uses the library:

```python
import os
import subprocess
import sys

CHECK = "from texts import pickup_text; assert pickup_text('2026-07-01T12:00+00:00') == 'Wed 14:00'"

def test_the_pickup_time_is_the_same_on_every_server() -> None:
    for zone in ("UTC0", "EST5EDT"):  # the zone of the live server, then a different one
        run = subprocess.run([sys.executable, "-c", CHECK], env={**os.environ, "TZ": zone})
        assert run.returncode == 0, zone
```

Rules

| Rule | Why | What breaks without it |
| --- | --- | --- |
| **Sort by the path that the library is on, not by its version number.** Does it help to decide, show or send something that people get? When you can't show that it doesn't, assume that it does | The number says only what its author believed | It's "only a small one", so nobody looks. It changed which clock a date uses, and every customer reads the wrong hour |
| **On such a path, update one library at a time, and change nothing else there.** The others can go together, if the whole group can go back | You have to know which one broke it. And going back takes along everything that was released with it | 14 updates land together. One is bad, and all 14 go back |
| **Run the checks the way the live system runs: its clock, its settings, its devices.** | A test shows only what holds where it ran | The tests ran on local time, and the server runs on UTC. The page was tried on a desktop, and people use phones |
| **On such a path, green tests are a reason to go on, and not the yes.** | They ask only what somebody thought of. Whoever reads the change sees a new number and green tests | Everybody trusted the tests, and none of them asked about this |
| **Check what your code relies on, and not only that it still runs:** errors, defaults, formats, order, the clock, and what's finished when a call returns | A weaker promise under the same signature gets past every type checker | An error has a new type, and your `except` never catches it again |
| **When the new version leaves you a choice, ask.** The architect answers, and the owner when it changes what people were promised | Which value counts is a business question, and the code runs either way | An order had one delivery date, and now each parcel has one. The code takes the first, and customers wait on the wrong day |
| **Look at what the build contains, not at what you asked for.** Compare its list of packages before and after | Packages bring others along | "We don't use that", and it came in with something else |
| **Keep the last version that worked, and name the event that ends the way back.** | The new version may write what the old one can't read | The old version is back, and it stops at the first new row |
| **A check that you add after a fault has to fail on the bad version, and pass on the good one.** | Otherwise nobody knows whether it sees the fault | There's a phone test now, and it would have been green on that day too |

Steps
1. **Plan.** For each update, write down both versions, where your code uses the library, and what people get from there. Sort it. When nothing uses the library anymore, take it out instead.
2. List what your code relies on, before you read the release notes. Then hold the notes against the list. "Internal improvement", "faster shutdown" and "simpler error handling" can all hide a changed promise.
3. Would a sentence in the design entry become false? Then it's a design change, and it goes to the architect first.
4. Put the updates on one path in an order. A reported weakness goes first, by itself, with the steps in `cache/practices/secure_development.md`. In a public repository, a weakness that somebody could still use never stands on the ticket. Tell the project manager and the owner.
5. **Build.** Keep the last build that worked, with the list of what's in it. Update one library, and explain each difference in the list of packages.
6. Run the checks. These are easy to miss:

| The library touches | Check |
| --- | --- |
| Dates and times | The same test in the time zone of the live server, and in another one. For new rules of a zone, `cache/data/times_and_time_zones.md` |
| A screen | The whole task on a phone. A small window in your own browser only shows the layout (`cache/screens/in_somebodys_browser.md`) |
| A call that can fail | The failure itself. Does your code still notice it? |
| Saved rows or waiting messages | The new version reads what the old one left. The old one reads what the new one writes |
| An outside service | Whether the version or a setting at the supplier has to change too |

7. An older result still counts only with a written reason why the update can't reach it.
8. **Hand over.** Write down the versions, the path, what you ran and where, what you couldn't check, the way back and what ends it. Say what to look at first when it's open, and on which device.
9. A merged update isn't a yes for the live system. Who gives that yes is in `special_instructions/live_system.md`. A standing yes covers only what it names, and only when what it asks for has been shown.

When an update has already broken something:
1. Stop the harm first. When you propose to go back, name everything else that goes back with it.
2. Find what differed between the checks and the live system: the clock, a setting, a device or the data.
3. Write the check that fails on the bad version, and passes on the last good one.
4. Bring the update back by itself, with that check.
5. If a standing yes let it through, tell the project manager which check it lacks.

When no new version comes any more:
1. Quiet isn't abandoned. A small library can be finished. It's a problem when a weakness stays open, or when it won't run on the next version of the language. What still gets repairs, and until when, is in `cache/running/what_runs_out.md`.
2. Write down which of its functions you really use. Often it's one or two.
3. Write tests for exactly these, with the odd cases, while the old one still works. Whatever comes next has to give the same answers.
4. Put the ways side by side, with what each one costs. Stay, with a reason and the day on which you look again. Write the one function yourself. Take another library (`cache/existing/which_one_fits_choosing_a_technology.md`). Or keep a copy, and look after it from now on.
5. Another library takes the owner's yes. When a design entry names the old one, the architect decides.

What a break looks like
- Every check is green, and customers read the wrong hour.
- It works at your desk. People call about a button on their phone, each call is solved by itself, and nobody sees the pattern for a day.
- Since the update, a number belongs to the wrong item, and there's no error anywhere.

When to push back
- **The ticket calls it routine, and people depend on that path.** Show the way from the library to what they get.
- **Several updates on one path are meant to go out together.** Show what going back would take along.
- **The new version drops a promise that the design relies on.** Show the check that fails. The architect can change the design, narrow the use, or hold the update.
- **It's meant to go live tonight, and nobody can look afterward.** Propose an hour in which somebody sees whether it works, and can help if it doesn't.

Watch for
- A severity score. It helps with the order. It doesn't show whether your build is affected.
- Another release, or a change at a supplier, on the same path at the same time. Go one after the other.

Done when
- Each update has its path, or the reason why there is none.
- The checks ran the way the live system runs, and the ticket says what nobody could check.
- The last version that worked is still there, and the ticket says until when it can come back.

Then open
- `cache/practices/secure_development.md`: a reported weakness, and which older results still count.
- `cache/practices/which_one_fits_approving_changes.md`: you want one yes for all routine updates.
- `cache/practices/release.md`: to get it to people.
- `cache/contracts/component_based.md`: to write down what you rely on as one set of tests for every version.
- `subjects/find_the_cause.md`: something is different, and you aren't sure that the update did it.
- `cache/running/what_runs_out.md`: the language, the database or the system below it loses its support.
