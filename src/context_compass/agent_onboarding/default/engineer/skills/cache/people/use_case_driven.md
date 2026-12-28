# Use-case-driven design: coding version

Purpose
- Build one whole path through a case, with the refusals that it owes, so that everybody gets a true answer, even after a lost reply.

Use it when
- The design ticket names a case and its endings, or says `use_case_driven`.
- A piece adds an ending, a channel or another writer to a case.
- Somebody lost what they had after a refused change, or got two of something after a retry.
- You are about to build a table, a handler and a screen as three pieces, and none of them can show an ending.

## Don't use it when

- The ticket has one rule and a few examples, and a protected operation already exists. Extend that operation, and test the examples.
- The case is already covered by one procedure (a transaction script) and a constraint in the database. That is a complete way to build a case. Don't put layers around it.
- The only reason is a folder. A package called `use_cases` proves nothing, and a few ordinary functions can build a whole case.

A small ticket isn't a reason to leave the write unprotected. How much is written down and how well the data is protected are two decisions.

## What it looks like in code

You recognize it by the paths. From the real entry point of each channel, every ending has a way to a rule, to a write or to no write, and to a stored result. Usually there are four operations: show offers, decide, find a result, show the current state.

```python
from dataclasses import dataclass
from threading import Lock

@dataclass(frozen=True)
class Request:
    child: str
    club: str

class Places:
    """Owns the places of all clubs. Every write to them comes through here."""
    def __init__(self, limits: dict[str, int]) -> None:
        self._guard = Lock()
        self._limits = limits
        self._held: list[Request] = []
        self._results: dict[str, tuple[Request, str]] = {}

    def take(self, reference: str, request: Request) -> str:
        """Decide once for each reference. The entry has checked the permission."""
        with self._guard:
            if reference in self._results:
                first, result = self._results[reference]
                if first.child != request.child:
                    return "not found"
                return result if first == request else "conflict"
            taken = sum(one.club == request.club for one in self._held)
            result = "yours" if taken < self._limits[request.club] else "full"
            if result == "yours":
                self._held.append(request)
            self._results[reference] = (request, result)
            return result

    def find_result(self, reference: str, child: str) -> str:
        """Say what happened to a request. It never takes a place."""
        with self._guard:
            first, result = self._results.get(reference, (None, "not found"))
            return result if first is not None and first.child == child else "not found"

    def held(self) -> tuple[Request, ...]:
        with self._guard:
            return tuple(self._held)
```

The lock stands for the transaction of your store. The sample has one condition. A second one, such as "no other club at that time", is checked inside the same guard. A stranger gets the same "not found" for a reference that exists and for one that doesn't.

In a real store:

- The caller's side has the reference (often called an idempotency key) before it sends the request for the first time. Without it, a lost reply leaves nothing to ask with.
- There is one row for each reference, and it is unique over everything that the case covers. If it is only unique within a day or a site, two submissions with one reference take two guards, and both commit.
- One transaction does it all. Claim the reference's row. Take the guards, in a fixed order if there are several. Check the conditions. Write the effect, the result and the messages that still have to be sent (an outbox).
- If another attempt wins the row, roll back. Read the winner's row under the caller's current permission, and answer from it.
- The guard is something that both writers touch: a row or a lock for the scope, or a constraint that rejects the second record. A conditional update on one row is enough when the decision depends only on that row. It isn't enough when the decision depends on other rows not being there. Another insert changes that answer, and a version number on your own new record doesn't notice that.
- An earlier step that admits requests claims the same row. A second record of who asked for what becomes a second truth.
- A request that waits in a queue can be withdrawn. The withdrawal and the worker lock the same row. The worker checks that the request is still open, in the transaction that would commit it. Otherwise a queued copy takes effect after the person was told that it is closed.
- An old request without the new field has the old meaning. Fill that meaning in before you match it with a repeat. Otherwise an honest repeat becomes a conflict.
- An expired reference is refused before anything is allocated. Keep a small marker or the date of issue, so that you still recognize it when the details are gone.

## Rules

The architect has the same rules with the same numbers and the same words. Use the number when you push back.

1. **One case for each goal. Channels with the same endings and the same rules share it.**
   - Why: a rule that lives in every channel gets changed in one of them.
   - What breaks: the website and the office each have their own "confirmed", and neither finds the other's result.
2. **A condition that can change before the decision is checked at the decision. It makes an ending, not a precondition.**
   - Why: what the screen showed is already the past when somebody presses the button.
   - What breaks: the code trusts the earlier look. It has no path for the refusal, and saves anyway.
3. **The commit decides. What a screen showed, or which request came in first, holds nothing unless the case says so.**
   - Why: requests from two channels have no common order until one of them commits. Winning by arrival needs a recorded arrival, one order across the channels and an end.
   - What breaks: one channel holds things quietly, and the others don't know about it.
4. **Every write that can change the answer goes through the same guard.**
   - Why: a guard stops only those who use it.
   - What breaks: the nightly import or an override by staff writes past it, and the last place is given away twice.
5. **A refused request changes nothing but its own recorded result.**
   - Why: people plan with what they still have.
   - What breaks: the message is right, and a hold, a reminder or a deleted old record stays behind.
6. **A move keeps the old until the new is taken. Both happen in one commit.**
   - Why: they asked for a swap, not for a cancellation.
   - What breaks: the code cancels and then books. The second call is refused, and the person has nothing. The tests of both calls stay green.
7. **Success is only reported from the committed result.**
   - Why: somebody acts on it, and an open transaction can still roll back.
   - What breaks: the message goes out, the write is undone, and the person shows up for nothing.
8. **Within the retry period, the same request again gets the first result. It adds no effect, even if the decision would come out differently now.**
   - Why: people and programs repeat because they didn't see the answer. They don't want a second one.
   - What breaks: the repeat takes a second place. Or it is decided again, and the person who has the place reads "full".
9. **The same reference with other content is a conflict. It changes nothing.**
   - Why: one reference stands for one intention. Compare what the person chose. What the system picked itself, such as a seat number, belongs to the result.
   - What breaks: somebody gets the old answer to a new wish. Or an exact repeat becomes a conflict, because the system would pick another seat today.
10. **Unknown is its own answer. It is never shown as a refusal, and it allows no fresh request until the first one is settled.**
    - Why: the first request may be saved already, or it may still be on its way.
    - What breaks: a timeout becomes "failed, please try again", and the person ends up with two.
11. **Asking what happened changes nothing, and it has its own permission.**
    - Why: people ask when they are unsure, and often somebody else asks for them. The right to read a result isn't the right to ask for something new.
    - What breaks: "check my request" takes a place. Or everybody who knows a reference sees what is behind it.
12. **What was decided then and what is true now are two answers.**
    - Why: the thing can have moved since.
    - What breaks: a lookup shows today's state as the old result, or the old result as today's state, and the person goes to the wrong place.

## Steps

Plan

1. Read the whole case, with the endings that other pieces build. Your piece can make them impossible.
2. Choose the paths that you build. Each one goes from the real entry to an ending. Write down the numbers of the endings that you build, and of those that you don't.
3. Say what gets exposed, because that decides what the piece owes:

   | The piece | What it owes |
   | --- | --- |
   | A trial with made-up people, and nobody else writes | One whole path from the entry to the stored result, and the lookup. Contests may wait |
   | The first live channel | A refusal for each condition, no permission, an input that is down, and the lost reply. Every live writer is behind the guard |
   | Another channel | Its own entry and its own way back to a result. The same decision |
   | An offer that people can accept later | The offer that has expired, and the thing that is gone by then. What they already had stays |

4. For each ending, write one line: what changes, what stays, what the person reads, and which record proves it. If the case doesn't say, ask the architect. Don't decide it in the code.
5. Find every writer of the facts that the decision reads. Look at the other channels, imports, overrides by staff, scripts and waiting lists. If an old system still runs, only one of the two may write the live data.
6. Say where the guard is and what it covers. Take the simplest one that holds for every writer.

Build

7. Build the thin path first: the real entry, the decision, the stored result, the answer, the lookup.
8. Add one refusal at a time, each with its test. Build the hardest one that going live needs early, and not last.
9. Send every channel to the same decision. Give each live channel a check that its normal entry gets there.
10. Use the words of the case for the operations, the endings and the tests.

Hand over

11. Name the version of the design that you built against. List each ending by number, with its test, the route that the test took, and the storage that it ran on.
12. Say what was only simulated, and what nobody has observed: a delivery, or a person who recovers alone.
13. "Tested" and "allowed to go live" are two decisions. The second one isn't yours.

When somebody reports a wrong ending:

1. Read the stored result and the history of exactly that request. One screenshot fits several histories. The change may have worked while the screen showed an older error.
2. Don't clean up with a fresh request. It can take something that the person never chose.
3. Stop the harm first. Put the agreed rule back on that route, and check the other writers of the same facts. Tidy up later.
4. Sort what you found with the table under "When to push back".

## Tests that prove it

Arrange each test so that a wrong version would give another answer. Read the stored facts before and after, and not only the reply: the requests, the thing itself, and the messages that wait to be sent. Hold the other writers still while you do. An entry in the access log isn't a change.

| Test | Arrange it so that | It has to show |
| --- | --- | --- |
| Usual path | Everything is possible | One effect. The record, the stored result and the answer agree |
| Each condition alone | Only this one fails. For a full club, the child is free. For a clash, the club has places | A refusal because of this condition, and nothing changed |
| Contest, in both orders | Both saw it free. One commits first, then the other way round | One effect, one refusal, and no success message for the second |
| A limit, or two times that touch | Exactly on it, and one step to each side | The ending that the case names for each. With the end left out, 10:00 to 10:15 and 10:15 to 10:30 don't clash |
| Move, refused | The target is taken after it was shown | The old one is untouched |
| Move, done | The target is free | The same thing at its new place. The old place is free |
| Lost reply | The reply is cut off after the commit, once after a success and once after a refusal | The lookup gives exactly that result, and creates nothing |
| Repeat after a success | The system would pick another seat now | The first result with its first seat. No new effect, no new message |
| Repeat after a refusal | The thing is free by now | The refusal again, and the thing is still free |
| Same reference, other content | The new wish would be possible | A conflict. The first result stays, and the new thing stays free |
| Expired reference | The thing is free | A refusal without an effect. The stored result can still be looked up while it is kept |
| Withdrawal of a waiting request | The withdrawal wins once, and the worker wins once | If the withdrawal wins, the worker saves nothing. If the worker wins, the person gets the result and can ask for a move |
| Something needed is down | Once before the decision, and once after the request may have arrived | "Not available" only for the first. "Unknown" for the second |
| No permission | The caller knows a valid reference | The same answer as for a reference that doesn't exist. No change |

```python
def test_a_refusal_changes_nothing() -> None:
    places = Places({"Chess": 1})
    places.take("ana-1", Request("Ana", "Chess"))
    before = places.held()

    assert places.take("ben-1", Request("Ben", "Chess")) == "full"

    assert places.held() == before
    assert places.find_result("ben-1", "Ben") == "full"
    assert places.find_result("ben-1", "Ana") == "not found"
```

For a contest, both sides have to see the thing as free before either one tries:

```python
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

def test_the_last_place_goes_to_one_child() -> None:
    places, both_looked = Places({"Chess": 1}), Barrier(2)

    def attempt(child: str) -> str:
        assert places.held() == ()
        both_looked.wait(timeout=5)
        return places.take(f"{child}-1", Request(child, "Chess"))

    with ThreadPoolExecutor(max_workers=2) as workers:
        assert sorted(workers.map(attempt, ["Ana", "Ben"])) == ["full", "yours"]
    assert len(places.held()) == 1
```

- This shows the shape, and it says nothing about your database. Run the contest again through the real entry points, on the storage that you deploy. Use two connections of their own, and control which one commits first.
- A stand-in that always says "free" can't show that the store protects an empty answer.
- Include the import and the script in a contest, if they can change the answer.
- For a time limit, measure from the moment the request is sent to the usable answer, at the place where the person needs it. "Still checking" at the limit is a miss for the final answer. A run without a record you can trust is reported as unknown, and not left out. One scripted success says nothing about 95 percent.
- A correct "unknown" doesn't show that a person can go on from there. Somebody has to try the recovery alone. If you had to point at the right button, say so.

## What a break looks like

| What you find in the code | What happens to people | Rule |
| --- | --- | --- |
| The check is in one function and the insert in another, with no shared guard and no constraint | Two of them have the last place | 2, 4 |
| "Change" calls cancel, and then book | The new one is refused, and the old one is gone | 6 |
| Two services own one condition each, and the caller asks one after the other | Both said yes, and the result breaks the rule | 4 |
| The reference is unique for each day | One reference books twice, on two dates | 9 |
| A repeat runs the decision again | Somebody who has a place reads "full" | 8 |
| The check for a repeat includes the seat that the system picked | An honest repeat becomes a conflict | 9 |
| The handler for a timeout creates a new reference and tries again | They get two | 10 |
| The message is sent inside the transaction, or before it | They act on something that was undone | 7 |
| "Not allowed" for one reference, and "not found" for another | A stranger learns what exists | 11 |
| The test of a refusal reads only the error page | Nobody knows what changed | 5 |
| One channel has its own copy of the rule | The rule changes in the other channel only | 1 |

## When to push back

First sort what you found:

| What you found | What it is | What you do |
| --- | --- | --- |
| You can produce a history, and the case has no ending for it | A missing decision | Take it to the architect. Don't pick an ending in the code |
| The case is clear, and the code breaks it | A defect | Repair it, and replay the bad order at the real entry. No pushback |
| The design may be fine, but nothing shows which request committed | Missing evidence | Recover the record, or run the histories that tell the two apart |

Push back when:

- The case has no ending for a history that you can produce. Write it in order: who saw what, who saved when, what each one was told. Ask which ending is meant.
- Two parts own one condition each. Show the order in which both say yes and the result is wrong. Ask for one owner, or for a rule about what happens when one of them fails.
- The time limit can only be met with old data. That changes the promise, so it is another design and not a tuning step.
- The provider can't do what an ending needs. It neither recognizes a repeat nor gives a final status. Then the owner has to choose between waiting and risking a second message.
- The slice would go live without an ending that it owes. Name the ending, and what happens to the person.
- The case asks for more than the goal needs. Show the one rule, the protected operation and the three examples that cover it.

## Watch for

- Work that is cut by layer. A finished table, a finished handler and a finished screen show no ending.
- Green tests for each endpoint, while the path across two endpoints is broken.
- A list of writers that came out of the design. Check it against the code. A list that looks complete hides the one that is missing.
- A test with a single writer as proof that the guard holds.
- A result from a trial that is quoted as proof for the live route.
- Three facts in one word: the provider took the message, the message arrived, the person answered.
- Sending again to a provider. It is safe while the provider recognizes the same key. If it offers a final status instead, wait for that status. Send again only when the first attempt can't take effect any more.

## Done when

- Each ending of the piece has a test that goes in through the real entry and reads the stored facts.
- The contest ran in both orders on the real storage, with one condition at a time.
- After a lost reply, somebody with permission finds the exact result, and nothing new exists.
- Every writer that you found goes through the guard.
- The handover says what was simulated, and which endings are still open.

## Then open

- `subjects/rules_that_must_never_break.md`: before you build the guard
- `cache/failure/idempotency_keys.md`: for the reference, the repeat and the retry period
- `cache/failure/transactional_outbox.md`: for messages that are saved with the decision
- `cache/failure/timeouts.md`: when a call can end without an answer
- `cache/storage/transaction_script.md`: when one procedure covers the case
- `cache/people/behavior_driven.md`: when the ticket brings agreed cases with their results
- `agent_onboarding/default/engineer/skills/testing_discipline.md`: to choose the smallest test that would notice the mistake
- `subjects/changing_what_exists.md`: when old requests and records don't have the new field
