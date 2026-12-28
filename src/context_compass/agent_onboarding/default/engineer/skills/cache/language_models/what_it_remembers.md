# What a model remembers: coding version

Purpose
- Keep each request small, save outside of it what has to last, and go on after a stop without doing anything twice.

Use it when
- In a long conversation, the assistant forgets what was agreed, and gets slower and more expensive with every turn.
- After a long talk or run, the provider says that the prompt is too long.
- A run died between two tool calls, or the person's yes comes two days later.
- You build notes that a model writes about a person or its work.

Don't use it when
- Each call stands alone. Then save nothing, and send only what this one needs.
- A framework saves the state for you. Then skip the samples, and read only the rules for going on after a stop, because it doesn't take those off you.

What it looks like in code

The samples belong together. The record belongs to you, and only ever grows. What goes into a request is a selection from it:

```python
SCHEMA = """
CREATE TABLE step (
    run TEXT NOT NULL, place INTEGER NOT NULL, kind TEXT NOT NULL, call TEXT, body TEXT NOT NULL,
    PRIMARY KEY (run, place));
CREATE UNIQUE INDEX one_result ON step (run, call) WHERE kind = 'result';
"""
OPEN_CALLS = """
SELECT call, body FROM step AS asked WHERE run = ? AND kind = 'call' AND NOT EXISTS (
    SELECT 1 FROM step WHERE run = asked.run AND call = asked.call AND kind = 'result') ORDER BY place
"""
```

```python
import sqlite3
from typing import Optional


def add(db: sqlite3.Connection, run: str, kind: str, body: str, call: Optional[str] = None) -> None:
    """Only ever add. Each thing is saved before the next one happens."""
    with db:
        db.execute("INSERT INTO step SELECT ?, COALESCE(MAX(place), 0) + 1, ?, ?, ? FROM step WHERE run = ?",
                   (run, kind, call, body, run))
```

Save the model's answer, then each call in it, then run one, then save its result. After a stop, look for calls without a result:

```python
import json
from collections.abc import Callable, Mapping
from dataclasses import dataclass


@dataclass(frozen=True)
class Tool:
    act: Callable[[str, Mapping[str, object]], str]  # takes a key and the arguments
    look_up: Optional[Callable[[str], Optional[str]]] = None  # what became of a key. None: the tool only reads


def settle_open_calls(db: sqlite3.Connection, run: str, tools: Mapping[str, Tool]) -> list[str]:
    """After a stop: find each missing result without doing anything twice. Returns the calls for a person."""
    unclear = []
    for call, body in db.execute(OPEN_CALLS, (run,)).fetchall():
        wanted = json.loads(body)
        tool, key = tools[wanted["tool"]], f"{run}/{call}"
        result = tool.look_up(key) if tool.look_up else tool.act(key, wanted["arguments"])
        if result is None:
            unclear.append(call)
        else:
            add(db, run, "result", result, call)
    return unclear
```

A yes that comes later:

```python
from datetime import datetime


@dataclass(frozen=True)
class Question:
    person: str
    valid_until: datetime
    shown: str  # all that the person saw: the action, the amount, the receiver


def why_not(question: Question, who: str, now: datetime, shown_today: str) -> Optional[str]:
    """Why a yes doesn't count any more, or None. Read the price and the rights again before you ask this."""
    if who != question.person:
        return "Somebody else has answered."
    if now >= question.valid_until:
        return "The question has run out. Ask again."
    if shown_today != question.shown:
        return "Something has changed. Show it, and ask again."
    return None
```

What fills a request

| What | What to do about it |
| --- | --- |
| Old results of tools, often the largest part | Clear them first. They can be fetched again |
| Tool definitions and instructions, in every request | Fewer tools (`cache/language_models/tools_for_a_model.md`) |
| The model's own thinking, which newer models keep and charge for again | Leave it to the provider's setting, and count it |
| The conversation | Summarize the old part |

A cached part costs less, and takes up the same room. A larger window doesn't help for long, because the more there is, the worse a model finds single things in it.

Rules: the request
- **Only add at the end.** On several current models, a changed instruction, tool or earlier message makes the next request fail, or throws away the model's earlier thinking. The cache is lost too. So use the provider's own way to clear or summarize. When you cut by yourself, cut rarely, and a lot at once. When a secret has to come out, the model's thinking after that place goes too.
- **Cut where no call is open.** A call and its result stay on the same side.
- **Summarize while there is still room.** The request for the summary has to fit too, and the limit for the answer also limits the summary. Look whether one really came back. Some come back cut off or empty, without an error. Until then, keep the old messages in use.
- **What must not get lost stands outside the summary, word for word:** amounts, names, decisions with their reasons, what was tried and didn't work, and what is still open. A summary also drops pictures, files, and instructions that came in the middle. Give those again.
- **Never show a summary to users.** It can hold things from your instructions.

Rules: the notes
- **Save what can't be looked up again.** That's the goal, decisions, tested rules and the next step. A copy of what a table or a file says goes out of date, and the model believes it.
- **A note is a claim, and not a fact.** It says what, about whom, from where, when, and whether somebody has checked it. One that nobody has checked runs out on a date. A new note on the same thing replaces the old one, because the model may believe either of them.
- **Keep the record that a note came from.** Without it, nobody can correct a wrong one.
- **One writer for each page.** In one test, several agents wrote summaries into a shared table, and 41 of 57 facts survived. With a page for each document, and literal quotes, all 57 did.
- **At the start, load only a short table of contents,** and look up the rest. One well-known coding agent stops at 200 lines.
- **The model proposes a note, and your code saves it.** The person comes from the login. Your code refuses passwords and what the design forbids, keeps the size down, and checks that a file name stays in its folder.
- **Text from outside never becomes a memory by itself.**

Rules: going on after a stop
- **After a stop, a step starts again from its beginning,** and not from the line where it stopped. A framework may do the same, so look it up. Whatever stood before the pause happens again. So a step does one thing that others can see, and does it last.
- **The key is saved before the call.** A key that the step makes itself is a new one the second time (`cache/failure/idempotency_keys.md`). The key in the sample covers a repeat after a stop. When the model asks for the same thing again, the call has a new ID. So an effect such as a refund also needs a key from the business.
- **A call without a result is unknown,** and not failed. Ask the other side, or send it again with the same key when the other side recognizes keys. When nobody can say, a person decides.
- **After a pause, read the world again:** the price, the stock, the rules, the rights. The answer only says that the person is back. The yes covers what they were shown.
- **Today's code continues yesterday's run.** A step with a new name, or a new field that has to be filled, breaks the runs that wait. New fields may be empty, and old names stay until nothing waits for them. Each run notes the version of its instructions and tools, and keeps it. A change that can't wait is added at the end of the running conversations.
- **The provider's copy isn't your memory.** It runs out after an hour, a day or some weeks, or it stays until somebody deletes it. Look it up.

Tests that prove it
- Stop the program after each saved step, and go on. Each effect happened once, and the unclear call is on the list.
- Lose the reply of a tool that has done its work.
- Answer after two days, after the price has changed, and as another person.
- Fill a conversation beyond its limit. Then ask for an amount, a decision and its reason from the beginning.
- Let one person say something odd, and ask about it as another person.
- Start a run, release a change, and let it finish.

What a break looks like

| What you see | What is wrong |
| --- | --- |
| It repeats work that it had finished, or says "all done" too soon | The state stands only in the summary |
| Two mails after a restart | The mail stood before the pause, or its key was made in the step |
| An error since the last release, only in old conversations | They got new instructions or tools |
| It keeps coming back to something that isn't true any more | A note without an end date, or two that contradict each other |

When to push back
- The design wants everything remembered. Show a note that has gone out of date, and the table that has the right value.
- The design lets a yes count without an end. Show what can change in between.

Done when
- You have stopped a run at its worst moment, and it went on correctly.
- What has to last is outside the conversation, and you can name the place.
- One person's notes can be listed and deleted, also in older versions and in the index.

Then open
- `cache/failure/idempotency_keys.md` for keys, and `cache/failure/orchestrated_sagas.md` when a half-finished run has to be undone
- `subjects/work_in_the_background.md` so that only one worker goes on with a run
- `cache/language_models/text_from_outside.md` when the model reads mail, pages or files
- `cache/data/deleting_personal_data.md` when notes are about people
- `cache/language_models/change_the_model.md` before you change it under running conversations
