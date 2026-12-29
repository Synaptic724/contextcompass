# CI/CD: coding version

Purpose
- Land each change in a state that anyone can build on, and ship exactly what was checked.

Use it when
- You are about to commit, and other changes have landed since you started.
- The shared line is broken.
- A check failed, was skipped, never ran, or passes only sometimes.
- You build the package that real users will get.

## Don't use it when

- **There is no repeatable check yet.** Landing often then gives you a line that is always broken. First write a quick build, and a check of the riskiest place where two parts meet.
- **The product rarely changes.** One shared line, one command that builds and checks, and a release that someone starts are enough. A full pipeline is software that somebody has to maintain.
- **Only for rule 6: old and new versions never meet.** That rule costs extra landings. Versions meet when copies get replaced one at a time, when jobs wait in a queue, when another part that is installed on its own calls yours, or when you may go back. If none of that is true, change both sides together. You can also do that when everything can stop for one planned move. Rehearse the move, and the repair forward, because going back may not work.

## What it looks like in code

To land a change is to put it on the shared line, often called `main`. A package is the built thing that gets installed. A candidate is the package and the settings that you want to ship.

- **One command** builds and checks the product from a clean copy of a commit. The code, the tests and the build steps are all in version control.
- **A fast first stage** runs for every landing. It builds the package, and runs the checks that are cheap and catch the worst breaks.
- **Later stages use that same package.** They run the slower checks: a real database, a whole path through the product, old and new versions together, load. None of them builds again. A slow check that is needed stays required, even when it reports after you have started something else.
- **A release manifest** says what belongs together. Name each thing in it by its digest, a fingerprint that is computed from the content. For each package it has:
  - the commit, the run that built it, the base image, the resolved dependencies, and the digest of the result
  - the settings bundle and the profile for each environment
  - the checks with their results, and the package that you would go back to
- **When several packages are built apart,** the manifest lists all of them, and the checks run on those versions together.
- **A gate** answers one question: what is still open for exactly this candidate?

```python
from dataclasses import dataclass
from enum import Enum
from typing import Dict, List, Set


class Outcome(Enum):
    """How one run of a check ended."""

    PASSED = "passed"
    FAILED = "failed"
    SKIPPED = "skipped"
    NEVER_RAN = "never ran"


@dataclass(frozen=True)
class Candidate:
    """What would go live. Each part is named by the digest of its content."""

    package: str
    settings: str


@dataclass(frozen=True)
class CheckRun:
    """One run of one check on one candidate."""

    check: str
    candidate: Candidate
    outcome: Outcome


def still_open(candidate: Candidate, required: Set[str], runs: List[CheckRun]) -> Dict[str, Set[str]]:
    """Return every required check without a clean pass, and what its runs showed."""
    answer: Dict[str, Set[str]] = {}
    for check in sorted(required):
        seen = {run.outcome for run in runs if run.check == check and run.candidate == candidate}
        if Outcome.PASSED not in seen or Outcome.FAILED in seen:
            answer[check] = {outcome.value for outcome in seen}
    return answer
```

- An empty answer means that nothing is open.
- A pass for another package or other settings doesn't count.
- A pass doesn't erase a failure on the same candidate. Someone has to explain the failure first.

## Rules

**1. Everyone lands small changes on one shared line.**
- Why: two changes that each work can fail together. When they meet while both are small, there are few suspects, and someone still knows the reasons.
- Do: land the smallest change that leaves the product working. When the rest isn't there yet, keep the new path unreachable or switched off, and check it both on and off.
- It isn't enough to pull the line into your own branch. You see the work of the others, and they still don't see yours.
- What breaks: every branch is green, and the days before a release go into one big merge.

**2. Check the combination that will land, then the commit that landed.**
- Why: a merge without conflicts only means that the texts fit. If someone changed what a function answers, your code still merges. Then it fails, or it quietly does the wrong thing.
- Do: run the required checks again when the line, a dependency or a setting has changed since your last run. After the landing, read which commit the checks ran on. Some tools make a new commit when they merge.
- In this team, the shared folder also holds the unfinished edits of other agents. A test run in the folder checks a mix that no commit contains. So check each commit by itself, in a clean copy that runs its own code (`cache/practices/git_in_one_folder.md`).
- What breaks: one version was reviewed, a second one was tested, and a third one is on the line.

**3. A broken line gets repaired first.**
- Why: everyone who starts now starts from something broken. They can't tell their own failure from yours.
- Do: when the cause is known and small, fix it. Otherwise revert. When other landed changes already depend on yours, a small repair is often safer, and a revert has to be checked together with them. Run the required checks on the result either way.
- One developer makes the repair: you, when your change broke it. Otherwise the project manager names somebody.
- Until the repair has passed on the line, keep two commits visible: the last good one and the current one. Work that depends on the broken part waits.
- A revert repairs the code. It doesn't touch what is live. That needs an action and a check of its own.
- What breaks: new work piles up on the broken part, and every further failure has more suspects.

**4. Build once. What was checked is what goes live.**
- Why: a second build of the same commit can pick up another dependency, tool or packaging option. Then your checks were about other bytes. How to fix them is in `cache/practices/the_same_everywhere.md`.
- Do: keep the package from the first stage, and select it by its digest. A version label or a moving tag such as `latest` helps you find a package. It doesn't prove which one you have. Compare digests of the same kind. The digest of an image and the digest of a list of images are about different things.
- Treat settings the same way. Record the digest of the bundle and the name of the profile in use. A change by hand in the live system makes new settings, and needs its own record.
- Keep the package that you would go back to for as long as you might need it, and fetch it once before you do. A digest doesn't bring the bytes back.
- A list of resolved dependencies can have gaps. When one of them matters, check it in a second record.
- When the checked package is gone, get it back, or run the checks on the new one as a new candidate.
- What breaks: staging and production ran two packages with the same name.

**5. A missing answer is not a pass.**
- Why: a green light only says that nothing complained.

| What happened | What you know | What to do |
| --- | --- | --- |
| The check ran and failed | The product, the expectation or the test setup is wrong | Find out which of the three |
| It never ran, because the runner stopped | Nothing | Repair the runner, and run the check on the same combination |
| It was skipped, and the total is green | The result that you need is missing | Fix the filter that skipped it, and run it |
| It passes and fails on the same input | Nothing that you can build on | Keep both results, and look for the cause. Use another check only if it supports the same decision, and write that down. When threads are part of it, `cache/concurrency/test_threaded_code.md` makes the fault show nearly every time |

- A pass is good for one next step: installing it with the feature off, showing it to a few, or opening it to everyone. Each step asks for evidence of its own.
- What breaks: someone runs the check again until it is green, and the fault that it had caught goes live.

**6. Old and new have to work together before anything writes the new form.**
- Why: copies get replaced one at a time, and jobs wait in queues. Going back puts the old code in front of new data.
- Do: first ship a version that reads both forms and still writes the old one. Confirm that it runs in every copy and every worker, and that it is the version you would go back to. Only then start to write the new form. The usual names are two-phase deployment, and expand and contract for stored data.
- A version that writes a record back has to keep the fields that it doesn't know:

```python
from typing import Dict, Optional


def cause_of(job: Dict[str, str]) -> Optional[str]:
    """Accept both forms. Jobs from before the change have no change_id."""
    return job.get("change_id")


def mark_sent(job: Dict[str, str]) -> Dict[str, str]:
    """Change one field, and keep every field that this version doesn't know."""
    return {**job, "status": "sent"}
```

- What breaks: an old worker builds each job again from the fields that it knows. It passes its own tests, and it drops `change_id` from every job that it touches. You find out after you went back.

From the installation on, the rules are in `cache/practices/release.md`: what counts as live, the way back, putting things right, and automatic release.

## Steps

**Plan**
1. Note the commit that you start from, and that its required checks passed. If the line is broken, rule 3 comes first.
2. Choose the smallest change that can land alone. Say what someone can see afterward, and what must still hold.
3. When both sides of a contract change, write the order of the landings into the plan.
4. Write down the expected result, the refusal, and the effects that must not happen. Do this before there is any output to look at.
5. Name the checks: the fast ones, the slow ones, and the ones that need the final package.
6. Say what can't be taken back once this is live, and which version is the way back.

**Build**
1. Run the focused checks while you work.
2. Bring in what has landed since you started. Run the required checks on the result.
3. Commit this piece and nothing else. Check that commit in a clean copy.
4. Land it. Confirm that the required checks ran on the commit that landed. Read the list of checks, not only the color.
5. If the line breaks, repair it before you do anything else.

**Hand over**
1. Name the commit that landed. The design engineer updates the context docs from it, never from the folder.
2. List the checks with their results, and the ones that didn't run.
3. If you built a package, name it and its settings by digest.
4. Say what is switched off, and what is still open and with whom.
5. Read the updated context docs against that commit, and confirm them.

**Go live:** `cache/practices/release.md` has the steps, how to count the results, and what to do when it fails live.

**Trace an odd report**
1. Find the original request by its ID and its time.
2. Find the process that did the last step for it, and the version and settings that it ran at that moment.
3. Compare them with the manifest, the build and the checks.
4. Ask whether this mix of versions was allowed and tested. If it wasn't, you have your first finding. Keep it apart from what the other parts did right.

## Tests that prove it

Before you trust a pass, ask which fault it would have caught.

| Case | What has to hold | What it catches |
| --- | --- | --- |
| The real caller against the real changed part | They agree on the answer and on the refusal | A stub that still gives the old answer |
| The new path switched on, then off | New behavior with it on, the old one with it off | A pass that never reached the new code |
| A request that has to be refused | Nothing changed and nothing sent, and the caller is told why | Half-done work |
| Two requests for the last free place, on a real database | One wins. The other keeps what it had | A rule that only holds for one request at a time |
| The reply gets lost, and the caller tries again | One change, one message, and the saved answer | A second change |
| A send times out, its fate is unknown, and the receiver wouldn't recognize a repeat | The job waits, and nothing is sent again | Doubled messages |
| The provider reports a final "not delivered", and the recipient's own record agrees | One new try for the same job | Work that stays stuck |
| The provider reports "not delivered", and the message had arrived | The job is held, and the contradiction is recorded | Blind trust in a status |
| Old records and waiting jobs on the new version, and new ones on the version that you would go back to | Both work, and no field is lost | A way back that damages data |
| Someone without the right to do it | Refused. Nothing shown, changed or sent | A gap in the access rules |
| Someone with the right reads protected data | Allowed, and logged with who, what and when | Access that leaves no trace |

- Compare the whole list of sent messages with what you expect. A test that only looks for the right message misses the second one.
- Give every test fresh data of its own. Only then can tests run side by side.
- Test with made-up people and a substitute provider. A substitute shows only the faults that you built into it, so say which promise stays unchecked until a real delivery confirms it.
- A smoke test after the installation shows that the basics work. It says nothing about speed, races, permissions or what a recipient got.

## What a break looks like

| You see | Look at | Do first |
| --- | --- | --- |
| Every branch is green, and older work keeps arriving as a big merge | When each change really landed, and which commit its checks ran on | Cut the work into pieces that fit together |
| A check or a review is older than the last change to the line | The commit that was reviewed, the one that was checked, and the one that landed | Run the affected checks again. Ask for a new review if the behavior changed |
| Production has the right version name and behaves like another one | The digest that was checked, and the digest that runs | Fetch the checked package, or check the new one as a new candidate |

## When to push back

Bring the proof to the architect, or to the project manager when it is about the plan.

- **The piece can't land alone.** Show the combination that fails. Ask for an order of steps that each leave the system working.
- **The design lets old and new versions share data, and they can't.** Show a record that the older version misreads or damages.
- **The tests can't show the effect that matters,** such as a real delivery. Say which promise stays unchecked, and what would check it.
- **A required check is so slow or so shaky that people work around it.** Show the times, with the wait for a free machine apart from the test. If the wait is the long part, a shorter test won't help.
- **The pipeline costs more than it saves.** Show how rare the releases are, and how short the checks.

## Watch for

- A stub that agrees with you. It repeats your picture of the other side.
- Flags and old readers that stay forever. Remove them when no waiting job and no supported version needs them.

## Done when

- The change is on the shared line, and every required check passed on the commit that landed.
- No check that was skipped, missing or shaky is reported as passed.
- What goes live is the package that was checked, by digest, with checked settings.
- The version that you would go back to was fetched, and it ran on what the new one writes.
- The context docs match the commit that landed.

## Then open

- `cache/practices/release.md`: when it goes to real users, or when that went wrong.
- `cache/practices/trunk_based.md`: for feature flags, for replacing something in steps, and for urgent fixes to an older version.
- `agent_onboarding/default/engineer/skills/testing_discipline.md`: when you decide which tests a piece needs.
- `cache/data/schema_evolution.md`: when stored data changes its form.
- `cache/failure/idempotency_keys.md`: when a request can arrive twice.
- `cache/failure/retries.md`: before you repeat a call that failed or timed out.
- `cache/access/keys_and_secrets.md`: when the pipeline needs a key, or shows one in its log.
- `cache/practices/which_one_fits_release_frequency_and_control.md`: when someone asks for more releases or for automatic ones.
