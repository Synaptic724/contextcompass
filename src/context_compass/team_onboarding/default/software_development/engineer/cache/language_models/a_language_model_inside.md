# A language model inside: coding version

Purpose
- Build the code around a call to a language model, so that nothing behind it has to trust the answer.

Use it when
- You add or change a call to a language model, or the code that uses its answer.
- The log says 200, and there's no answer in it. Or the JSON ends in the middle.
- The same mail got two different answers, and both of them did something.
- Somebody asks what a call will cost before it's built.
- Anybody can edit the instructions for the model, and nobody knows which version gave an answer.

## Don't use it when

- You run it once for yourself, and nobody else relies on the result.
- The question is how good the answers are. Open `cache/language_models/test_a_models_answers.md`.
- The model calls your functions, or reads what strangers wrote. Then `cache/language_models/tools_for_a_model.md` or `cache/language_models/text_from_outside.md` comes on top.

## What it looks like in code

| Piece | What it does |
| --- | --- |
| Request | Takes typed facts, and gives back the instructions, the facts, the form and the limits. It has no network, so a test can read it |
| Adapter | The only piece that knows the provider. It sends the request, and translates every ending into yours |
| Check | Reads the form, then holds each value against your own data |
| Use | Saves the answer with its version. Then it acts, or hands the case to a person |

**The endings.** The same thing looks different at each provider. A refusal is a stop reason at Claude, a part of a completed response at OpenAI, and an error 400 at Gemini. So each provider gets its own translation:

```python
from enum import Enum
from typing import Sequence


class Ending(Enum):
    DONE = "done"
    CUT_SHORT = "cut short"
    REFUSED = "refused"
    BROKEN_FORM = "broken form"
    WANTS_TOOL = "wants a tool"
    BUSY = "busy"  # not accepted, and may go out again later
    BLOCKED = "blocked"  # money, key or a faulty request: a person has to act
    SILENT = "silent"  # it may have run
    UNKNOWN = "unknown"  # a name that this code has never seen


def ending_at_claude(stop_reason: str) -> Ending:
    names = {
        "end_turn": Ending.DONE,
        "max_tokens": Ending.CUT_SHORT,
        "model_context_window_exceeded": Ending.CUT_SHORT,
        "refusal": Ending.REFUSED,
        "schema_enforcement_failed": Ending.BROKEN_FORM,
        "tool_use": Ending.WANTS_TOOL,
        # There are more, such as "stop_sequence", "pause_turn" and "compaction". Add what your requests can bring.
    }
    return names.get(stop_reason, Ending.UNKNOWN)


def ending_at_openai(status: str, types: Sequence[str], reason: str = "") -> Ending:
    """`types` has the type of each output item, and of each part inside it. `reason` tells why it's incomplete."""
    if "refusal" in types or reason == "content_filter":
        return Ending.REFUSED  # after a refusal, the status still says "completed"
    if "function_call" in types and status == "completed":
        return Ending.WANTS_TOOL
    names = {"completed": Ending.DONE, "incomplete": Ending.CUT_SHORT}
    return names.get(status, Ending.UNKNOWN)
```

| Ending | What to do |
| --- | --- |
| Done | Check the form, then the values. A refusal in ordinary words also ends like this, so give the form a value for "can't answer" |
| Cut short | Don't read it. Thinking counts toward the limit, so even an empty text can be one. Once more with more room or less thinking. The same limit mostly fails again |
| Refused | Drop what came before it, also a complete tool call. Don't send the same request again. Where the provider allows it, another model may answer. Otherwise go the plain way. A refused turn that stays in the conversation gets the next ones refused too |
| Broken form | Drop it. Once more, then the plain way. When it keeps coming, the form asks for something that the input doesn't have |
| Wants a tool | Run tools at this ending only |
| Busy | Wait as long as the response says, then go by `cache/failure/retries.md` |
| Blocked | No repeat helps. When it's the money or the key, stop all calls and tell a person. When it's only this request, such as one that is too long, set the case aside |
| Silent | It may have run, and may be charged. A plain call changes nothing, so it can go out again. One with tools that run at the provider may have acted, so look first |
| Unknown | It's no answer. Log the name. Providers add new ones without a new version |

Errors need more than their number, because 429 stands for "too fast" and also for "no money left":

```python
from typing import Optional

# Names from Claude, OpenAI and Gemini, as of December 2026. Their lists have more.
MONEY = frozenset({
    "enforced_spend_limit_reached", "credit_balance_exhausted", "organization_spend_limit_exceeded",
    "project_spend_limit_exceeded", "api_key_spend_limit_exceeded", "organization_usage_limit_exceeded",
    "payment_required", "quota_exceeded"})
REFUSALS = frozenset({"safety", "prohibited_content", "blocklist"})


def ending_of_error(status: int, code: str, should_retry: Optional[bool] = None) -> Ending:
    """`should_retry` is the header `x-should-retry`, if there is one."""
    if code in REFUSALS:
        return Ending.REFUSED
    if code in MONEY or should_retry is False or status in (400, 401, 402, 403, 404, 413):
        return Ending.BLOCKED
    if status in (429, 503, 529):
        return Ending.BUSY
    return Ending.SILENT if status >= 500 else Ending.UNKNOWN  # such as 504: its time ran out while it worked
```

**The form.** Let the provider enforce it, and check all of it again with your own type. A shortest length, for example, is enforced by OpenAI, accepted and not enforced by Claude, and dropped without a word by Gemini (December 2026). Make every field required, and allow `null` where the input may have nothing. Otherwise the model may invent a value.

```python
from typing import Literal, Optional

from pydantic import BaseModel, ConfigDict, Field


class Proposal(BaseModel):
    """What the model may say about one mail. Nobody believes it yet."""

    model_config = ConfigDict(extra="forbid")

    wish: Literal["refund", "exchange", "question", "none of these"]
    order_number: Optional[str] = Field(description="As it stands in the mail. Null if there is none")
    words: str = Field(min_length=1, description="The words in the mail that show the wish")
```

**The values.** They get held against a record of your own:

```python
from dataclasses import dataclass
from datetime import date
from decimal import Decimal


@dataclass(frozen=True)
class Order:
    customer: str
    delivered: date
    amount: Decimal
    refunded: bool
```

```python
from datetime import date, timedelta
from decimal import Decimal
from typing import Mapping


def decide(proposal: Proposal, mail: str, sender: str, orders: Mapping[str, Order], today: date) -> str:
    """Our own data decides. The proposal only says where to look."""
    order = orders.get(proposal.order_number or "")
    if order is None or order.customer != sender or proposal.words not in mail:
        return "to a person"
    in_time = today - order.delivered <= timedelta(days=30)
    small = order.amount <= Decimal("50")
    alone = proposal.wish == "refund" and in_time and small and not order.refunded
    return "refund" if alone else "to a person"
```

**One version, one answer.** Instructions, model, settings and form get one version together, such as a hash over all of them. The answer is saved with it before anything acts on it.

```python
from dataclasses import dataclass
from typing import Callable, MutableMapping


@dataclass(frozen=True)
class SavedAnswer:
    text: str
    version: str


def answer_for(case: str, saved: MutableMapping[str, SavedAnswer], ask: Callable[[], SavedAnswer]) -> SavedAnswer:
    """Ask once for each case. After a crash, go on with the answer that is there."""
    if case in saved:
        return saved[case]
    return saved.setdefault(case, ask())
```

`ask` gives back only an answer that has passed the check. In a real store, `setdefault` is an insert that keeps the first row, so two workers end up with the same answer. The effect behind it still needs its own protection against running twice.

**What it costs.** New input, input read from the cache, input written to it and output each have their own rate. Multiply, and add up all calls of the case.

- Count with the provider's counting function and the exact model, together with the instructions, the form and the tools. Four characters for each token is too rough, and one provider's newer models count about 30% more for the same text.
- Take the rates from the provider's price page, on the day. Output costs about five times as much as new input, and thinking counts as output (December 2026).
- Let the adapter sort out the usage numbers. OpenAI's input includes what was read from the cache, and Claude's leaves it out. Otherwise your sum counts it twice, or not at all.
- Over a certain length, such as 100,000 or 272,000 tokens, some models charge more for the whole request. Work out the longest cases by themselves.
- A conversation or an agent sends everything again with each turn. With 5,000 tokens at the start and 2,000 more in each turn, 10 turns send 140,000 tokens, and 40 turns send 1,760,000.

**What makes it cheap to repeat.** A prompt cache at the provider keeps the work that went into the front of a request.

- It compares from the first token on, and the first difference ends it. So tools, instructions, examples and shared documents come first, always in the same order. The case comes last, and so does today's date.
- Add to a conversation, and don't rewrite what was sent.
- Below a smallest length, nothing is cached, and no error says so. It's 512 to 4,096 tokens, depending on the model. Look at the usage numbers.
- Entries live for minutes: 5 at Claude and 30 at OpenAI, unless you pay for longer. Writing costs a quarter more than new input, and reading a tenth or less. So it pays from the second use on (December 2026).
- Before you send many at once, send one, and wait until its answer has begun.
- OpenAI's models from GPT-6.2 on put the field `instructions` after the input, and never cache it. There, lasting instructions go into the first message.
- It saves money and time. The answer is still a new one each time.

**Many that can wait** go out as a batch, for half the price, and come back within 24 hours. The order is open, so give each one an id of your own. Look at every single one. Some fail or run out of time, and at Claude a refused one counts as succeeded.

**What goes out, and what the log keeps.**

- Build the request from named fields, and never from a whole record.
- No private details in the form, such as in a list of allowed values. It's stored apart from the text, with less protection.
- Switch off the storing that you don't need. OpenAI's Responses and Google's Interactions keep every answer unless you say no. In Google's free tier, people may read what you send, so no real data goes there.
- Log the case, the version, the model that answered, the ending, the tokens and the time. Leave the text out. An error message can hold it too, so log its code. When you need texts to find a fault, they get a place of their own, and a day on which they go.

## Rules

The architect has the same rules in the same words.

| Rule | Why | What breaks without it |
| --- | --- | --- |
| **The model proposes, and code or a person decides.** Whatever changes something, costs money or reaches somebody passes a check that doesn't ask the model | It can be wrong with any wording, and it can't know what your data says now | A refund for an order that doesn't exist |
| **A right form isn't a right answer.** Hold what it says against your own data before anybody relies on it | The form is enforced while the answer is written. Nobody checks whether it's true | A valid order number of another customer |
| **Only a finished answer gets read.** Refused, cut short, broken, busy, blocked and silent each have a way on | Several of these come with status 200, so no error handler sees them | Half a list is saved as the whole one |
| **Ask once, save the answer, then act.** The same question can get another answer | A repeat isn't the same work. It's a new opinion | A restart changes its mind after the first effect |
| **Instructions, model, settings and form are one version.** They change together, after a review and a run of the cases, and go back together. Each answer keeps the version that gave it | One word can change answers that nobody was thinking of | "Since Tuesday it's worse", and nobody can say what changed |
| **Every run has limits that the model can't move:** calls, tokens, time and money | A model doesn't see your bill. A loop ends when it says so, or never | One case that runs all night |
| **Only chosen facts go out.** Field by field, and with a number in place of a name where that's enough | What is sent can stay with the provider for weeks | A new column in the record goes out, and nobody decided that |
| **The rest goes on without the model.** There is a plain way, or the cases wait where people can see them | Providers have outages, and models end | One supplier stops the whole shop |
| **A yes covers what was shown.** When the recipient, the amount or the text changes, it takes a new one. No answer is a no | The person agreed to one thing, and the world goes on while they think | An old yes sends a new amount |

## Steps

Plan
1. Take the table of who decides from the design. Name for each value what you hold it against. If there's nothing, ask the architect who looks at it.
2. Look up what the provider says about endings, errors, forms, prices and storing. These pages change every few months.
3. Count an ordinary case and the longest one. Put the price and the time in the plan, with the repeats that the provider's library makes by itself.
4. Add the way on for each ending, the fields that go out, and the limits with their numbers.

Build
5. Build the plain way first, and keep it working with the model switched off.
6. Write the request and the adapter, with a fake for each ending. Then the check, then the saving, and the effect last.
7. Read one whole request before the first real call. Use made-up data until the owner has agreed to what goes out.

Hand over
8. Tell the design engineer where the instructions stand, and their version, the model, the settings and the limits. Say what each ending does, what goes out, and what the log keeps.

## Tests that prove it

They need no model, only fakes.

- Each ending, also an unknown name: nothing is read, and the case takes its way on.
- The right form with an invented order, somebody else's order, and one that was refunded before: no effect.
- Stop the program between the answer and the effect: the model isn't asked again, and the effect happens once.
- An empty account: one alarm, and no more calls.
- The model switched off: the rest works.
- The requests of two different cases are the same up to the case. This one guards the cache.
- Put a made-up phone number into the record: it's neither in the request nor in the log.
- The limit for calls is reached: the run stops, and people can see the case.

```python
def test_a_right_form_with_a_strangers_order_goes_to_a_person() -> None:
    orders = {"7001": Order("customer 1", date(2030, 5, 2), Decimal("20"), refunded=False)}
    mail = "Order 7001 came broken. Please refund it."
    proposal = Proposal(wish="refund", order_number="7001", words="Please refund it")
    assert decide(proposal, mail, "customer 1", orders, date(2030, 5, 9)) == "refund"
    assert decide(proposal, mail, "customer 2", orders, date(2030, 5, 9)) == "to a person"
```

## What a break looks like

- `temperature=0`, "so that it always says the same". Claude's current interface and OpenAI's thinking models refuse it, and Gemini ignores it without a word. It never was a promise.
- The text is parsed before anybody looks at the ending.
- A search pattern fishes the decision out of running text. It should have been a field.
- A sum, a date or an id from the answer is used as it is.
- The instructions stand in a console or a table that anybody can edit. OpenAI closed its own store for saved prompts in November 2026. Keep them in the code, next to what uses them.
- The customer's name or the time stands at the top of the instructions, so every request pays the full price.

## When to push back

- **The design wants the same answer every time.** Show ten runs of one case. Offer the first answer, saved, or a rule.
- **It has the model add up or compare.** Show the wrong ones, beside a function that does it.
- **It promises an answer in two seconds.** Show 50 real calls, the usual ones and the slowest. Offer an answer that comes later.
- **A person has to confirm 200 of them a day.** Show how often they change something. Offer limits in code, and a question only for what is left.
- **An agent takes the same steps nearly every time.** Show the traces. Offer a fixed row.

## Watch for

- **Text that people see while it's written.** A refusal or a cut can follow when half of it is on the screen. Show it live only when nothing has to be checked first.
- **The provider's library repeats too.** Claude's makes three attempts in all. Count them, or switch them off.
- **Its time limit can be ten minutes** (`cache/failure/timeouts.md`).
- **A lower output limit doesn't save anything.** The model doesn't see it, and what a cut answer wrote is still charged. Ask for less text, fewer fields or less thinking.
- **Cheap first, then strong.** When code can tell a failure, run everything with little thinking, and only the failures again with more. One test saved about 40% that way. The failures take twice as long.

## Done when

- Every ending has a test, also one with an unknown name.
- No value reaches an effect without a line that holds it against your own data.
- The plan has the price of an ordinary and of the longest case, and the limits stand in the settings.

## Then open

- `cache/language_models/test_a_models_answers.md` for the cases that every change has to pass.
- `cache/language_models/change_the_model.md` when the provider ends a model, or a better one comes.
- `cache/failure/retries.md` for who repeats, and how often.
- `cache/storage/stored_answers.md` when one answer should serve many.
- `cache/running/a_bill_that_grows.md` for one limit on money over all calls, and for what the provider's own limit really stops.
- `cache/language_models/answers_from_your_own_documents.md` when it answers from your files.
- `cache/language_models/what_it_remembers.md` when a conversation gets long, or a run has to go on after a stop.
