# Errors and logs: coding version

Purpose
- See that everybody who has to know about an error gets something that they can act on

Use it when
- You write code that can fail, and don't know what to catch, what to say or what to log
- Somebody at a screen reads "Error 500, IntegrityError"
- The log has 200 errors every night, and nobody looks at them
- Something broke, and the one fact that you needed wasn't in the log
- A job says "completed", and part of its work is missing

Don't use it when
- Your code sits between parts that already check and answer. Let the error pass. The same check in every part makes code brittle, and soon the checks differ.
- It does harm right now. Stop that first (`team_onboarding/default/software_development/general/team/incident_loop.md`).
- You want to know why something broke. Open `subjects/find_the_cause.md`.
- You decide which alarm calls somebody. Open `cache/running/monitoring.md`.

What it looks like in code

```python
from enum import Enum

class Payment(Enum):
    PAID = "paid"
    DECLINED = "declined"  # a final no
    NOT_SENT = "not sent"  # nothing happened
    UNKNOWN = "unknown"  # it may have gone through
```

```python
from typing import Callable

def pay(charge: Callable[[str, int], bool], request: str, cents: int) -> Payment:
    try:
        return Payment.PAID if charge(request, cents) else Payment.DECLINED
    except ConnectionRefusedError:
        return Payment.NOT_SENT
    except (TimeoutError, ConnectionResetError):
        return Payment.UNKNOWN
```

- It catches what it has an answer to. Any other error is a defect, and passes through.
- The rest of the shop knows these four endings, and never the provider's error names.
- `request` is the number of this payment. It stays the same at every try.

Who hears about it, and what each of them gets. This time, no answer came back:

| Who | What they need | This time |
| --- | --- | --- |
| The code that called | Which ending it is, to choose the next step | `Payment.UNKNOWN` |
| The person at the screen | What is true now, and the next safe step | "We don't know yet whether you have paid. Please don't pay again. You'll see it under My orders within an hour." |
| The log | What somebody needs to follow it | `payment request=7f3a try=1 ending=unknown at=2031-05-02T09:14:07Z version=1.4.2 provider=live` |
| A person, by alarm, when it can't wait | What people can't do, since when, and the first step | "9 payments without an answer since 9:14. Look them up at the provider." |

First find out which kind it is:

| What happened | Does another try help? | What to do |
| --- | --- | --- |
| Nothing to do, such as an order that's already paid | It's no error | Count it, and go on |
| The request is wrong, such as a date that isn't one | No | Refuse it, and name the field and the rule |
| They may not do this | No | Refuse it. When even the existence of the record is private, answer as if there were none |
| It clashes with what's there now, such as a seat that was just sold | Not the same one | Say so, and offer another choice |
| It failed for the moment, such as a busy provider | Probably, after a pause | A few tries with growing pauses. Then set it aside, on a list of its own, with the reason |
| A final no, such as a declined card | No | Give it, with the reason, to somebody who can do something about it |
| Everything fails, because the provider is down | Not soon | Stop sending, keep the work due, and tell a person |
| A defect in our own code | Not before it's repaired | Stop, and let it be seen |
| **We don't know,** because no answer came back | Only when a repeat is safe | First find out what became of it |

Rules
- **Catch only what you can answer, as close to where it happens as you can.** The part that talks to the outside turns a foreign error into one of your endings. There, the database's `IntegrityError` becomes "just sold", when it's about the seat. Next, the part that asked can pick another way. Everything else passes through to the part that runs the whole action. That one ends it, and says so. Catching everything and going on turns a defect into missing data.
- **No answer means unknown, and not "no".** Don't send, pay or book anything again before you know what became of the first try. Otherwise the customer pays twice.
- **An agreed refusal is an ordinary ending. A broken promise in our own code is a defect.** The first one gets a name that the caller can see, as a value or as an error type of your own. The second one fails loudly. Check what comes from outside with ordinary code, because assertions can be switched off.
- **Keep refusals apart when the next step is different.** One error for "wrong", "not allowed" and "just sold" leaves only "Please try again". That's bad advice for most of them.
- **For every ending, a person reads what is true now, and the next safe step.** Say "paid" only when it's saved. Leave out class names and tables, because nobody can act on them. The number of the request may stay, for when they ask.
- **One number goes through all the tries, and all the parts.** It stands for what the person wanted. Every part that works on it writes it down, and each try is counted. Otherwise three tries look like three orders.
- **Log what it takes to compare a bad run with a good one:** the number, the try, the ending, the version, the settings in effect, and when it happened. When it was written down can be hours later. Good runs leave an entry too, or there is nothing to compare with.
- **Every logged error has somebody who acts on it.** When it has to be now, a person gets an alarm. When it can wait, it becomes a ticket. When nobody has to do anything, it isn't an error: count it, or repair what causes it. People learn to skip a full log, and then they miss the real one.
- **Silence isn't health.** After its work, and not before, a job says how many it took, finished, set aside and doesn't know. When that report doesn't come, the state is unknown.
- **Log a number that leads to the record, never the private part.** Logs get copied into alarms and tickets. A reason names the field and the rule, and not the value.

Steps
1. Plan: list every call that leaves your part, and every way in which it can end. Next to each ending, write who hears what, and what happens next. What the design doesn't say is a question to the architect. What people get instead is the owner's choice.
2. Plan: decide how much stops when one row is bad. Only the row, when rows don't depend on each other. Its whole group, when they only make sense together. The run, when the input as a whole can't be trusted.
3. Build: name the endings at the edge, write the sentence for each one, and build log entries from named fields.
4. Build: when an error can't be written down, stop the run. Otherwise the row is gone without a trace.
5. Hand over: take one number, and follow it from the click to the end with nothing but the log. What you have to guess is missing in it.
6. Hand over: list the errors that need somebody, who that is, and the first step. The design engineer needs them for "Running It".

When the log is full already, group the entries by the part that failed, and not by their text. Give each group its kind from the table, and somebody who acts. Start with those that hide a defect or an unknown ending.

Tests that prove it

| Try | You should see |
| --- | --- |
| The provider takes the money, and its answer gets lost | "Unknown", its sentence on the screen, and no second payment |
| An error that nobody planned for | The run stops, and doesn't say "completed" |
| One bad row among ten | Nine are done, one is set aside with the field and the rule, and the counts add up |
| A striking made-up word in the private field | The word is in no log, message or alarm |
| One order that takes three tries | One number, and three tries in the order in which they happened |
| A job that never starts | Somebody hears that its report is missing |

What a break looks like
- `except Exception:`, a line in the log, and then "completed".
- Customers report it, and the log has had it for days.
- The list says "failed", and the provider took the money.
- After an outage, 300 orders are set aside, and somebody sends each one again by hand.
- A page shows the last value, and not that it's from yesterday.

When to push back
- The design says "show an error". Bring the list of endings, and ask what people should read and do for each one.
- The design counts a lost answer as "failed". Bring the test in which the first try went through.
- The provider can't say what became of a request, and a repeat isn't safe. Then it happens perhaps twice, or perhaps never. The owner chooses which.

Watch for
- The button under the sentence. "Try again" after an unknown ending starts a second order, unless it sends the same number.
- An agent on the list of those who get an alarm. It looks only while its session is open. A person comes first.
- How long entries are kept. One that's gone before somebody looks helps nobody. What a law asks for isn't covered here, so ask the owner.
- A full or slow list for what's set aside. The healthy work waits behind it.

Done when
- Every call that leaves your part has its endings, and "we don't know" is one of them.
- For each ending, you can say what the caller, the person and the log get.
- You followed one number from the click to the end.
- Every logged error has somebody who acts on it.

Then open
- `subjects/what_happens_when_it_fails.md` when you plan what goes on without the other side
- `cache/failure/retries.md` when another try helps
- `cache/failure/idempotency_keys.md` when a repeat has to be safe
- `cache/failure/circuit_breakers.md` when everything fails at once
- `cache/failure/dead_letters.md` when you build the list for what's set aside
- `subjects/security.md` when private data could get into a log
- `cache/screens/several_languages.md` when people read the message in more than one language
- `cache/storage/audit_log.md` when you have to prove later who did what
