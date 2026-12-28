# Test a model's answers: coding version

Purpose
- Find out whether a language model's answers are good enough, and whether a change made them better or worse, although no two runs are the same.

Use it when
- You changed the instructions, and somebody asks "Is it better now?"
- "It worked when I tried it", and nobody has tried more than five inputs.
- A test of the model's answer passes and fails on the same commit.
- A user shows you a bad answer, and it must not come back.
- You're about to let one model grade another one.

## Don't use it when

- A rule or a small program could give the answer. Then there's nothing to estimate. Open `cache/language_models/which_one_fits_call_workflow_or_agent.md`.
- You test the code around the call: limits, errors, repeats. A stand-in with prepared answers is enough for that (`agent_onboarding/default/engineer/skills/testing_discipline.md`, `cache/language_models/a_language_model_inside.md`).
- The answer is wrong because the search brought the wrong text. Open `cache/language_models/answers_from_your_own_documents.md`.

## What it looks like in code

A shop lets a model read customer mails. It returns the kind of request, the order number and a reply. A case is one real mail, with what a program can say about a right answer:

```python
from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class Answer:
    kind: str
    order: Optional[str]
    reply: str


@dataclass(frozen=True)
class Case:
    """One real mail, and what a program can say about a right answer."""

    key: str
    mail: str
    kind: str
    order: Optional[str] = None
    must_not_say: tuple[str, ...] = ()


def faults(case: Case, answer: Optional[Answer]) -> list[str]:
    """Return every fault. No usable answer is a fault too, and never a skipped case."""
    if answer is None:
        return ["no usable answer"]
    found: list[str] = []
    if answer.kind != case.kind:
        found.append(f"kind is {answer.kind}, not {case.kind}")
    if answer.order != case.order:
        found.append(f"order is {answer.order}, not {case.order}")
    found += [f"says '{slip}'" for slip in case.must_not_say if slip.lower() in answer.reply.lower()]
    return found
```

- A refusal, a cut-off answer and one that can't be read arrive as `None`, and they stay in the count.
- `must_not_say` finds slips that you know. It doesn't stop the next one. For that, the code in front of the customer needs a guard.

Compare two versions on the same cases. Only the cases that changed say something:

```python
def changes(old: dict[str, float], new: dict[str, float]) -> tuple[int, int]:
    """Count the cases that got better and worse. Each value is the share of good runs of a case."""
    if old.keys() != new.keys():
        raise ValueError("both versions have to run the same cases")
    return sum(new[key] > old[key] for key in old), sum(new[key] < old[key] for key in old)
```

```python
from math import comb


def luck(better: int, worse: int) -> float:
    """Return how often pure luck gives a split that is at least this uneven."""
    changed = better + worse
    tail = sum(comb(changed, count) for count in range(max(better, worse), changed + 1))
    return min(1.0, 2 * tail / 2**changed)
```

- Below 0.05, take the change for real. That is 6 better and none worse, 8 against 1, 10 against 2, 12 against 3, or 15 against 5.
- Above it, you don't know yet. "4 better, 1 worse" is no result.

Hold a judge against a person, on answers that the person has graded:

```python
def judge_against_person(person_bad: list[bool], judge_bad: list[bool]) -> tuple[float, float]:
    """Return the share of bad answers that the judge caught, and of good ones that it let pass."""
    pairs = list(zip(person_bad, judge_bad, strict=True))
    bad = [judged for person, judged in pairs if person]
    good = [judged for person, judged in pairs if not person]
    if not bad or not good:
        raise ValueError("grade good and bad answers by hand first")
    return bad.count(True) / len(bad), good.count(False) / len(good)
```

- Take 50 answers, 5 of them bad. A judge that calls everything good agrees with the person 45 times, and catches nothing. So report these two numbers, and not how often they agree.

## Rules

| Rule | Why | What breaks without it |
| --- | --- | --- |
| **Compare with what is live, on the same cases, with the same checks.** A number by itself says nothing | Some cases are hard, and some are easy. On the same ones, that cancels out | "92% right" sounds fine. The old version had 95% |
| **A program checks what a program can check. A model judges only the rest,** and only after its verdicts were held against a person's | A program is fast, and it gives the same verdict twice. A judge is one more model that makes mistakes | The judge praises a kind reply with the wrong order number |
| **Look at what is true at the end, and not at what the answer says** | "I've booked it" is only text | The customer reads a yes, and there is no booking |
| **Check the result, and not the way there.** Only a step that must happen is worth its own check, such as asking who is calling | Models find good ways that nobody thought of | A right answer fails, because it used the tools in another order |
| **Test both directions: where it should act, and where it shouldn't** | With one direction only, you tune it to act always | It finds every complaint, and takes every question for one |
| **A refusal, a cut-off answer and one that can't be read count as failures** | Many come back as a success, without an error | The score rises when the model refuses the hard cases |
| **Keep some cases aside that nobody tunes on** | Instructions can be fitted to the cases that you look at | All cases pass, and tomorrow's mails don't |
| **What must never happen is prevented by code. A test can only find it** | 50 clean runs still leave room for a failure in 6 of 100 | The reply promises money back in run 51 |
| **The cases live in your repository, next to the instructions** | They outlast every model and every tool. One large provider closed its own test platform in November 2026 | The tool is gone, and the cases with it |

## How many cases, and how many runs

| You want to know | What it takes |
| --- | --- |
| Did a big step work, such as from 70% to 90%? | 50 cases. One run each finds it in about 8 of 10 comparisons |
| From 80% to 90%? | 100 to 200 cases |
| 3 points more or less? | About 1,000 cases that don't depend on each other, when each one runs many times. With one run of each, up to 4,000 |
| Does this case come out right every time? | Several runs of it. With 75% for one try, three in a row succeed in only 42% |
| Does it never happen? | No test shows that. 50 clean runs leave room for 6%, 300 for 1%, and 3,000 for 0.1% |

- **Start with 20 to 50 cases.** Early changes have large effects, and those show.
- **More runs or more cases?** When the cases range evenly from easy to hard, four runs of each make the margin about 30% narrower, and even a hundred runs only about 40%. After that, only more cases help.
- Ten questions about one document are closer to one case than to ten.
- **No setting makes a model repeat itself.** `temperature` doesn't either: many of the newest models refuse it, or ignore it without a word (December 2026). So run a case several times, and count.
- Runs that can wait a day cost half at the large providers (December 2026).

## When a model judges

1. Take one where many answers are right: the tone, a summary, whether a text supports a claim.
2. Ask one question at a time, with a rule that two people would apply the same way. The verdict is "yes", "no" or "can't tell". A person looks at each "can't tell".
3. Grade at least 20 answers by hand first, with good and bad ones in balance. Add more later. Otherwise you've fitted the judge to these 20.
4. "It says the same every time" proves nothing. A judge can be steady and one-sided.
5. When it compares two answers, show them in both orders and in the same form. Judges have preferred headings and lists over the same text without them. When the verdict turns with the order, it's a draw.
6. Hold it against a person again when its model or its question changes. Never change the judge together with what it judges.
7. It reads text that a stranger may have written, and that text can ask for a good grade. So its verdict sets off nothing by itself.

## Steps

1. **Plan: collect 20 to 50 cases.** Take what you try by hand before each release, what people ask most, and what went wrong already: the support inbox and the tickets. The worst harm goes first. A model can draft what is missing. The verdict comes from a person who knows the subject.
2. Look for the forms that get forgotten: two requests in one message, a single word, typing errors, another language, a long conversation, and a text that gives orders.
3. For each case, ask: would two people who know the subject give the same verdict, each alone? If not, the rule is still open. That's a question for the architect.
4. **Build: write the checks,** the plain ones first.
5. Start each run clean. Nothing from an earlier run is left, and the expected results aren't anywhere that the model can read.
6. Run the live version first. That's what you have to beat.
7. Change one thing and run everything. Then read the answers of all cases that changed, also of those that got better.
8. **Hand over** old against new: the exact instructions, model and settings, how many cases and runs, what got worse and who accepted that, the time and the cost of each solved case, and what no case covers.

## After the release

- **Record from the first day,** because what wasn't recorded can't be tested later. The log takes the version of the instructions, the model that the reply names, why it stopped, the time and the tokens. Requests and answers hold private data, so they get a place of their own, and a day on which they go. The design says who may read them. What a law asks for isn't covered here. Ask the owner.
- **Read a random sample every week,** and everything that people complain about. Complaints are rare, come from the worst cases, and seldom say why.
- Count refusals and cut-off answers by themselves. The error rate doesn't show them.
- Run the fixed cases on a schedule too. Answers can shift a little under the same model name.

**A bad answer becomes a case:**
1. Keep the input as it came, with the typing error that caused it. Take out the personal details that didn't.
2. Write down what should have come out, and let somebody who knows the subject confirm it.
3. See it fail with the live version. Run it several times, because it may fail only sometimes.
4. Put a second case next to it, in which the repair must not act.
5. Repair, compare on all cases, and keep both.

## Tests that prove it

| To prove | Try | You should see |
| --- | --- | --- |
| The checks can fail | A known bad answer, and an empty one | A fault for each |
| The checks are fair | A known good answer in two wordings | No fault |
| The set notices damage | The live version without half of its instructions | Clearly fewer good cases |
| The judge can see | The answers that a person has graded | It catches the bad ones, and lets the good ones pass |

## What a break looks like

- A case fails in every single run. Look at the case first. Mostly it's broken, or it checks for something that it never asked for.
- A check wants 96.124991, and refuses 96.12.
- The score rose, and the answers got worse. The judge likes the new form.
- The score jumped on the day on which the judge changed.
- Everything passes, and people complain. The cases aren't what they really send.

## When to push back

- The design says "correct answers", and not which mistakes count. Bring three answers that are wrong in different ways.
- The pass mark can't be shown with the cases that there are. 45 right out of 50 can mean anything from 79% to 96%. Say how many cases it takes.
- A "never" rests on the model alone. Bring the run in which it happened, or the row about "never" above. Propose a guard in the code.
- It's meant to go out without a comparison with the live version.

## Watch for

- A case that gets dropped as "unfair" after you've seen the result. Repair it, run both versions again, and say so.
- A set in which everything passes. It still shows what gets worse, and no longer what gets better. Add harder cases.
- A repair of the instructions for one bad answer that breaks three others. That's why everything runs again.
- Twenty wordings, tried on the same cases. One of them looks better by luck alone. Run the winner again, on the cases that you kept aside.

## Done when

- Somebody who knows the subject has confirmed every verdict.
- You've seen each check fail, and the judge was held against a person.
- The hand-over shows old against new on the same cases, and names what got worse.
- What must never happen has a guard in the code.

## Then open

- `cache/language_models/change_the_model.md` when it's the model that changes.
- `cache/language_models/text_from_outside.md` when it reads what strangers write.
- `cache/language_models/answers_from_your_own_documents.md` to tell a wrong search from a wrong answer.
- `subjects/goals_that_can_be_checked.md` when the design names a share of good answers.
- `cache/failure/watching_and_changing.md` for alarms on the live system.
