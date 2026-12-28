# Orchestrated sagas: coding version

Purpose
- Finish work that spans several systems, or undo it properly, even when the process dies halfway

Use it when
- Steps in different systems belong together and can't share a transaction
- The design entry or the design ticket names a saga, a coordinator or a compensation
- A function makes several remote calls and undoes them in an `except` block
- Someone has to see which step a long process is in, and for how long

## Don't use it when
- Every update fits in one short transaction. It keeps a stronger promise with less code.
- There is one part of your own and one provider. A saved hold, one handler that can be repeated and one scheduled job for refunds recover just as well. You still have the steps and the compensation, but no coordinator that runs as a service.
- A step can't be undone, or a rule has to hold at every moment across both systems. Go back to the architect. The boundary or the order of the steps has to change.

A saved record and a scheduled job in the same application are a full coordinator. Take a workflow engine only when you need what it adds, such as timers or replay.

## What it looks like in code
A shop holds stock for a buyer, who pays on the payment provider's page. The payment can arrive after the hold has ended. The states have names that people understand.

```python
from enum import Enum


class Step(Enum):
    PAID = "paid, hold not confirmed yet"
    SOLD = "sold"
    REFUND_DUE = "refund due"
    REFUND_SENT = "refund sent, result unknown"
    REFUNDED = "refunded"
```

The coordinator is a saved record, and a job that moves it on.

```python
from dataclasses import dataclass
from typing import Callable, Protocol

KEY_WINDOW = 23 * 3600.0  # shorter than the time for which the provider remembers a refund key


@dataclass
class Purchase:
    """The saved progress. A restart goes on from here."""

    hold_id: str
    payment_id: str
    refund_key: str
    step: Step = Step.PAID
    refund_until: float = 0.0


class Parts(Protocol):
    def confirm(self, hold_id: str, payment_id: str) -> bool: ...

    def was_refunded(self, refund_key: str) -> bool: ...

    def refund(self, refund_key: str, payment_id: str) -> None: ...


def advance(purchase: Purchase, parts: Parts, save: Callable[[Purchase], None], now: float) -> None:
    """One pass of a scheduled job. A TimeoutError ends the pass, and the next pass resumes."""
    if purchase.step is Step.PAID:
        if parts.confirm(purchase.hold_id, purchase.payment_id):
            purchase.step = Step.SOLD
        else:
            purchase.step, purchase.refund_until = Step.REFUND_DUE, now + KEY_WINDOW
    elif purchase.step in (Step.REFUND_DUE, Step.REFUND_SENT):
        if parts.was_refunded(purchase.refund_key):
            purchase.step = Step.REFUNDED
        elif now < purchase.refund_until:
            purchase.step = Step.REFUND_SENT
            save(purchase)  # first the record, then the money
            parts.refund(purchase.refund_key, purchase.payment_id)
    save(purchase)
```

This may send a refund twice, and that is safe only because the provider promises never to pay twice for one key. When that promise ends, the job stops sending and a person takes over.

Stock decides about its own hold. The guard and the change are one write, and the decision is saved. `decision` has one row for each payment.

```python
import sqlite3


def confirm(db: sqlite3.Connection, hold_id: str, payment_id: str, now: float) -> bool:
    """Decide once for this payment. A repeat gets the same answer, even after the hold has ended."""
    with db:
        new = db.execute("INSERT INTO decision VALUES (?, ?, 0) ON CONFLICT DO NOTHING", (payment_id, hold_id))
        if new.rowcount:
            sold = db.execute(
                "UPDATE hold SET state = 'sold' WHERE id = ? AND state = 'held' AND ? < ends_at", (hold_id, now)
            ).rowcount
            db.execute("UPDATE decision SET confirmed = ? WHERE payment_id = ?", (sold, payment_id))
        row = db.execute("SELECT confirmed FROM decision WHERE payment_id = ?", (payment_id,)).fetchone()
    return bool(row[0])
```

## Rules
- **Give each state in between an owner, a meaning that people can see, and a way out.** Others see the saga while it's half done. A purchase in a state that nobody named stays there, and nobody can answer the buyer.
- **Save the step and the identity of the next command before the command goes out.** After a crash, the next run repeats the same command. Without the saved identity it makes a new one, and the effect happens twice.
- **Let each part decide about its own data, in one guarded write.** The coordinator only asks. Stock checks that this hold is still held and hasn't ended, in the same write that sells it. At exactly the end it's too late. With a check before the write, an expiry job or another buyer gets in between.
- **Give a repeated command the saved decision, even after the deadline.** The first reply may have got lost. A new look at the clock would say "too late" about something that is already sold, and a refund would follow.
- **Compensate only after a verified business refusal. After silence, ask first.** "The hold has ended" is a refusal. A timeout isn't one. A refund after a timeout can give back the money for an order that went through.
- **Compensation amends the one effect it belongs to, and leaves alone what others changed in the meantime.** Release this hold. Don't write the old stock count back, because that erases what other buyers did. A refund for a late payment doesn't take the stock back from its new owner either.
- **An empty lookup is not permission to send. Either the receiver prevents duplicates, or only one sender can act and nothing earlier can still arrive.** Two workers can both ask, both hear "no refund yet", and both send one. The first way needs a key that the provider promises to recognize, for two requests at once and for as long as one can arrive. The second way needs more than a lease, because the request of a stopped worker can still be on its way.
- **Bring every trigger to the same record.** A callback, a timer and a reconciliation job can all find the same refund. Reconciliation compares your records with the provider's, and settles what's missing or different. With one row for each payment, the three can't start three refunds.
- **Keep three times apart: when the other side did it, when you heard about it, and when your write decides.** The clock of your own database decides about your hold. Compare it with a provider's time only when it's written down, and tested, how the two relate. Otherwise treat the payment as uncertain and look it up.
- **Check a callback before you act on it.** Check its sender, reference, amount, currency and result. The buyer's return to your page proves nothing about the payment.

## Steps
Plan
1. Take the states and the deadlines from the design. For each step, write down what it commits, how it can be refused, and what undoes it.
2. Ask three questions about each step. What if the reply gets lost? What if the process dies right after the commit? What if the command comes twice, or late?
3. Read each provider's contract. Does it recognize a repeat, and for how long? Can you ask it what happened?
4. Put a table in the plan: each state, its owner, how old it may get, and its way out.

Build
5. Save the record before the first command. Make every command of every part repeatable.
6. Give each run of the job a claim on its record, so that two runs don't write over each other.
7. Show the state and its age. Hand over to a person what the job can't settle: a refund that stays unknown for long, a final refusal, or a result with another amount or payment.

Hand over
8. Tell the design engineer the states, who decides what, what each compensation undoes, and who gets the open cases.

## Tests that prove it
- Stop the process after every commit, one after the other, and start it again. The flow finishes, and nothing happens twice.
- Lose the reply to the confirmation, let the hold end, and repeat: still "sold", and no refund.
- Let the payment arrive after the hold has ended and the stock went to someone else: one refund, and the new owner keeps the stock.
- Confirm at exactly the end of the hold: refused.
- Run the expiry job and the confirmation at the same moment: one wins, and the other changes nothing.
- Give the same buyer an old hold and a new one. The old payment doesn't confirm the new hold.
- Let two workers both hear "no refund yet", and let both send: one refund at the provider.
- Make the provider's lookup fail: the state stays "unknown", and nothing is sent again.
- Let the key's lifetime run out: nothing is sent, and the case goes to a person.

## What a break looks like
- One long function with several remote calls, and an `except` that refunds. It recovers only while the process lives.
- Compensation that writes an old value back.
- The current step is only in memory or in a log.
- The coordinator checks the rules of a part itself, and tells the part the result.
- Each attempt at a refund has a new key.
- No screen and no number shows the purchases that are neither sold nor refunded.

## When to push back
- Everything fits in one transaction, or a smaller version does the same. Show it with the same open states and the same recovery after a crash.
- The design undoes something that can't be undone, such as a message that a person has read. Ask for another order of the steps.
- A rule has to hold at every moment across two systems. Show the state in between that breaks it.
- The provider doesn't recognize repeats and can't be asked. Show its contract. Nobody can promise exactly one refund then.
- A state has no owner or no way out.

## Watch for
- A coordinator that collects rules from everywhere. It knows the order of the steps. The parts keep their own rules.
- A rule for real orders that's applied to a purchase that never became one. "Canceled too late, so we keep the money" doesn't fit a hold that had ended before the payment counted.
- A caller, a lock or a transaction that stays open while a person pays. A hold is a saved state with an end. Return that, and let the caller go.
- A change of the flow while purchases are open. They go on with their old keys and their old terms.

## Done when
- A restart at any point leads to "sold", to "refunded", or to an open case with an owner and an age
- Every command has a saved identity, and a repeat gets the saved decision
- Tests cover the late payment, the lost reply and the two workers

## Then open
- `cache/failure/idempotency_keys.md` for commands and refunds that can be repeated
- `cache/failure/transactional_outbox.md` for commands that must go out after a commit
- `cache/describing/state_machines.md` to write the states and their transitions down
- `cache/failure/choreographed_sagas.md` when the parts react to each other instead
- `cache/language_models/what_it_remembers.md` when a language model picks the steps
