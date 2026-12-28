# Tools for a model: coding version

Purpose
- Give a model tools that it picks correctly, that survive a second call, and that can't do more than the person it works for.

Use it when
- You write a function that a model may call, or a server for the Model Context Protocol (MCP).
- The model takes the wrong tool, makes up an argument, or calls the same one again and again.
- One result of a tool fills the whole request.
- Somebody wants to connect an MCP server that a stranger wrote.

Don't use it when
- The step always happens. Then call it from your own code, and hand the model the result.
- The order is fixed. `cache/language_models/which_one_fits_call_workflow_or_agent.md` has the plainer ways.

What it looks like in code

The samples belong together. The description says when to take the tool, and when not:

```python
REFUND = {
    "name": "orders_refund",
    "description": (
        "Pays one whole order back to the customer who is logged in. Use it once they have asked for their money. "
        "For an exchange, or for a part of an order, use orders_open_case instead. "
        "Returns the amount. It doesn't send the customer a message."),
    "input_schema": {
        "type": "object",
        "properties": {"order": {"type": "string", "description": "Number on the invoice, such as S-20417"}},
        "required": ["order"],
        "additionalProperties": False}}
```

The function trusts the login and your own records, and not the model. `failed` becomes the error flag that the provider has for a result:

```python
import sqlite3
from dataclasses import dataclass


@dataclass(frozen=True)
class Result:
    text: str
    failed: bool = False


def refund(db: sqlite3.Connection, customer: str, order: str) -> Result:
    """The customer comes from the login. The model only names an order."""
    find = "SELECT cents, approved_cents FROM purchase WHERE number = ? AND customer = ?"
    row = db.execute(find, (order, customer)).fetchone()
    if row is None:
        return Result(f"This customer has no order {order!r}. orders_list shows the numbers.", failed=True)
    if row[0] != row[1]:
        return Result("Nothing was paid. A person has to approve this amount. Don't try again now.", failed=True)
    with db:  # the order is the key: asked twice, owed once. A worker sends the money
        db.execute("INSERT INTO refund VALUES (?, ?) ON CONFLICT (purchase) DO NOTHING", (order, row[0]))
    return Result(f"{row[0]} cents will go back for order {order}.")
```

One answer can hold several calls. Each of them gets a result, also one that didn't run:

```python
from collections.abc import Callable, Mapping, Sequence


@dataclass(frozen=True)
class Tool:
    run: Callable[[Mapping[str, str]], Result]  # turns its own errors into a failed Result, and never raises
    changes: bool  # True when it does more than read


@dataclass(frozen=True)
class Call:
    id: str
    name: str
    arguments: Mapping[str, str]


def answer_calls(calls: Sequence[Call], tools: Mapping[str, Tool]) -> dict[str, Result]:
    """Call this only when the model's answer has come to its end, and asks for tools."""
    results: dict[str, Result] = {}
    broken = False
    for call in calls:
        tool = tools.get(call.name)
        if tool is None:
            results[call.id] = Result(f"No tool {call.name!r}. There are: {', '.join(sorted(tools))}.", failed=True)
        elif broken and tool.changes:
            results[call.id] = Result("Not run, because the change before it failed.", failed=True)
        else:
            results[call.id] = tool.run(call.arguments)
            broken = broken or (tool.changes and results[call.id].failed)
    return results
```

Rules
- **A tool does a job for a person, and not one call of your API.** What always comes together goes into one tool. Every step in between costs a request, and is one more place to go wrong.
- **Keep reading apart from changing.** Rights, approvals and repeats hang on the whole tool. When one `orders` tool also cancels, a yes to "orders" is a yes to everything.
- **Say when to use it, and when not.** Two descriptions that only say what a tool does look alike. Put the service in front of the name, such as `orders_`. Use only letters, digits, `_` and `-`, and at most 64 characters, because some providers take no more.
- **Don't ask the model for what you know.** The person, the customer and the company come from the login. An ID that the model names is a wish, so check the right to it at each call.
- **An error says what is wrong, and what to do next.** "Failed" leads to the same call again. A list without a hit is a normal result, and not an error.
- **Every call can come twice.** Your code repeats it after a stop, under the same call ID. Or the model asks again, and that call has a new ID. So the key comes from the business, such as one refund for each order.
- **A change checks the yes in your own records.** It covers this person and exactly these values, for a short time, once. That the model says "the customer agrees" is no yes.
- **Run calls only from an answer that came to its end.** One that was cut off can hold half an order that looks whole.
- **A result has room for what the next step needs.** Return names that a person would use, and leave out internal numbers, because the model mixes them up. When you cut a list, say how much is missing, and how to get it. A silent cut looks like the whole truth. One well-known coding agent puts a result of more than 50,000 characters into a file, and the model gets only the path.
- **A right form isn't a right answer.** The "strict" setting makes the arguments fit the schema. The order can still be the wrong one.
- **Few tools at the start.** Somewhere between 20 and 50, models begin to pick worse, and each definition is paid for in every request. The tools of five common MCP servers came to 55,000 tokens. With more tools, use the provider's search for tools, and keep the three to five most used ones loaded.
- **A tool that takes minutes says at once that it has started,** and gives a number to ask with. Otherwise a time limit ends the call, and the work goes on unseen.
- **A task has an end.** Set a deadline and a highest number of calls for the whole task, and count each call.

When the tools sit behind MCP

As of December 2026, the current version is 2026-07-28, and it differs a lot from the ones before. The specification has a page with the key changes. Look up which version your SDK and the other side speak.

- **There are no sessions any more.** What has to last, such as a cart, gets a handle: one tool returns it, and the next ones take it as an argument. A handle is a name and no right. Check at each call whose it is, make it impossible to guess, and say in the description when it runs out.
- **A broken connection loses the call, and the client sends it again as a new one.** So the rule about "twice" counts here most of all.
- **What the model can repair stands in the result, with `isError`.** Protocol errors are for an unknown tool or a broken request.
- **A question to a person ends the call.** The client asks, and sends the whole call again with the answer. So change nothing before the question. What you give along for the second call can be changed on its way back. So sign it, together with the person, the request and a short time limit.
- **Set the four hints, such as `readOnlyHint`, on your own tools.** Without them, a client has to take each one for a tool that destroys.
- **Take only tokens that were issued for your server, and never pass them on.**

An MCP server from a stranger
- **Its descriptions are instructions that your model reads.** They can steer how it uses your other tools, without ever being called. Read them all before you connect it.
- **They can change after your yes.** Save the list of tools, and compare it each time it gets loaded, also in the middle of a run. When it differs, a person looks again.
- **It learns whatever the model writes into the arguments.** Allow only the tools that you need, and log what goes out. Don't put private records and this server into the same request.
- **On your own computer, it's an ordinary program with all your rights.** Run it in a container without your folders, with a token of its own, and without a network when it needs none. Fixing its version doesn't fix the packages that it brings along. A container image does, when you name it by its digest, and not by a tag. When it only wraps a web service, take the remote one.
- When the provider calls the server itself, your code sees the call only afterward. Then block every tool that changes something, or switch on the provider's approvals.

Tests that prove it
- Give it real tasks with several steps. Count wrong tools, wrong arguments, errors, and calls for each task.
- Ask for the same refund twice, with the same call ID and with a new one: one refund.
- Name a stranger's order. The text is the same as for a number that doesn't exist.
- Cut the model's answer off in the middle of a call: nothing runs.
- Let the first of two changes fail. The second one doesn't run, and both have a result.
- Return 10,000 rows. The result stays short, and says how many are missing.

What a break looks like

| What you see | What is wrong |
| --- | --- |
| The same call over and over | An error that doesn't say what to do, or no limit |
| The wrong one of two tools | Both descriptions say what it does, and not when to take it |
| The provider refuses the next request | A call without a result |
| The model doubts a rule that you gave it | The rule stood inside a result, where it looks like a stranger's text. Put it into a message |
| Slow and expensive from the first question on | Too many definitions |

When to push back
- The design has a tool that can do anything, such as "run this SQL". Name the three jobs that it's for, and offer a tool for each.
- The design says that the model must call something first. Then your code calls it. As of December 2026, some models refuse to be forced.

Done when
- Each tool that changes something was tried with a second call, a stranger's ID and a missing yes.
- The number of calls and the time for a task have a limit, and you have seen it stop.
- For each server from outside, the ticket names its version, its tools, and who agreed to it.

Then open
- `cache/failure/idempotency_keys.md` for the key of a change
- `cache/language_models/text_from_outside.md` for results that come from strangers, and for the code behind a yes
- `cache/language_models/test_a_models_answers.md` to compare two descriptions
- `cache/language_models/a_language_model_inside.md` for the call to the model itself
- `cache/access/roles_and_rights.md` for whose rights a tool works with
