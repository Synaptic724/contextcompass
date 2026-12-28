# Describe how to use a part: docs version

Purpose
- Let anybody use a part from its entry alone, without opening its code.

Use it when
- Somebody asks how to use a part, or wants to do one thing with it.
- A change alters what others call: what they give, what they get, or what a second call does.
- An entry says how a part works inside, or is so long that nobody finds the one operation that they came for.

What to write down
- **Write for somebody who wants to do one thing, and won't open the code.** For each operation that others call, say what to give, what comes back, what holds then, what else it sets off, and what isn't promised.
- **What no signature shows.** What you leave out, callers read off today's code, and then rely on it.
  - What does each value mean, and in which unit? For a time or a day: in which zone?
  - What has to be true before the call?
  - In which order do results come?
  - How long may a returned value be used?
  - Does a second call do it twice?
- **A line for each outcome, with the caller's next step.** A failure must not look like a "no": a database that is down isn't "sold out". "Saved" and "only accepted" are two outcomes. Over a network, no answer is one too. Say how the caller finds out what happened, and whether it may send again.
- **A line "Not promised".** It tells callers what not to build on, and developers what they may change without asking. What a caller relies on today, although nobody promised it, goes here, and to whoever decides the design.
- **"None" where there is nothing to say.** Otherwise nobody can tell empty from forgotten.
- **One real call,** copied from a caller or a test at that commit, with its place. An example that somebody only typed has never run. Beside it, the mistake that people make most, or "none known yet".
- **Each answer has its field** in the guide for `src_components`. The other four fields are for whoever changes the part. When an entry has an older, shorter form, give it all twelve fields when you touch it. What you can't find out now says "not checked".

| What a caller asks | Field |
| --- | --- |
| What is it for, and what isn't it for? | Purpose |
| What do I give, and what has to be true before? | Inputs |
| What comes back, and what do I do with each outcome? | Outputs |
| What can I count on, and what not? | Invariants/Guarantees |
| What does a failure look like, and may I try again? | Failure Modes |
| Who opens it, and who closes it? | Lifecycle/Cleanup |
| Does it wait, and may two call it at once? | Concurrency/Threading |
| What does it set off, and where do I see that it worked? | Observability |

- **About a page.** The outside goes into `### Component: <name>`, and the inside into `### Subcomponent: <name>`. The index tool returns a whole section. With both in one, whoever only wants to call the part reads the inside too.
- **A good answer to "How do I use this?",** from a parcel service:

```text
### Component: Notices
Read at commit 9c41e07. The inside: `Subcomponent: Notice Queue`.
- Purpose: tells a customer something, by text or mail. Not for staff: they have the day list.
- Responsibilities: picks the customer's channel, and hands each notice to the provider.
- Inputs: the customer's id, the name of a text in `texts.py`, the values for its gaps (money in
  cents), and a key. You make the key: one for each thing that you want to say. Save your own
  change first, because a notice can't be taken back.
  In use, in `src/pickup/shelf.py`, `on_arrival`:
    notices.send(parcel.customer_id, "arrived", {"shop": shop.name}, key=f"arrived-{parcel.id}")
- Outputs: one of three.
    Accepted     Saved, and will be sent. It hasn't arrived yet. Go on.
    SwitchedOff  The customer wants no notices. Don't try again. Show it on the page.
    TryLater     Nothing was saved. Call again, with the same key.
- Owned State: the table `notices`. No other writer found.
- Lifecycle/Cleanup: none. `notices` is a module, with nothing to open or to close.
- Concurrency/Threading: doesn't wait for the provider. Two calls at once are fine.
- Invariants/Guarantees: one key makes one notice, for 30 days, because the table refuses a
  second one (`test_same_key_one_notice`).
  Not promised: when a notice arrives, and in which order two of them do.
- Failure Modes: an unknown text raises `UnknownText`. That's a mistake in your code. Don't catch it.
  When the provider is down, the notice waits, and you have nothing to do.
  Most common mistake: a new key for the second try. The customer gets it twice.
- Observability: `notices.state(key)` says "waiting", "handed over" or, after a day, "given up".
  "Handed over" means that the provider has it, and not that somebody has read it.
- Extension Points: a new text goes into `texts.py`. Nothing else changes.
- Key Files (C1): `src/notices/api.py`, `src/notices/queue.py`
```

In which words
- **The caller's words:** "sold out", and not the name of a database error.
- **What the part does, and not how it decides.** Callers build on whatever they know. But never hide what they need to act: one "failed" for both "sold out" and "try later" leaves them stuck.
- **A status says what the part knows.** "Accepted" isn't "sent", and "sent" isn't "delivered".
- **The promise itself stands in the design entry.** Don't copy it. Say how the code keeps it, and which test shows that.
- **Signatures stay in the docstring.** When it's wrong or missing, open a ticket with the place and what the code does, and tell the owner.

How to compare it with the code
1. Begin at the public way in: what others import or call. Write the commit on the entry.
2. Follow each operation to every way out: each return, and each error that reaches the caller. What is saved by then?
3. Open two real callers. What do they do with each outcome, and what do they count on?
4. Open the tests of its refusals.
5. Look for what proves you wrong (`working/check_a_claim_against_the_code.md`).
6. Hold it against the design entry. What only happens to be so today isn't promised. Without a design entry, go by what the tests hold, and say so.

What a break looks like
- A caller handles an outcome that the entry doesn't have, or the entry has one that the code no longer gives.
- A time-out comes back as a "no".
- A caller takes an id apart, counts on an order, or keeps a value for too long.
- Others import from the inside, or write the part's table. Often the part doesn't offer what they need.

Watch for
- **An answer that stands only in a message.** The next one asks again. It goes into the entry first, and the ticket names the section. When an open patch will change it, the ticket names that too.
- **A search that led nowhere.** The word goes on the list of other names (`working/rename_split_or_remove_a_part.md`).

Done when
- Whoever asked has written the call from the entry alone.
- Every outcome has a next step, and every empty line says "none".

Then open
- `working/write_the_first_docs.md` when the part has no entry yet.
- `working/turn_a_plan_into_a_patch.md` when a plan changes what others call.
- `subjects/describe_the_tests.md` to say what the test behind a promise shows.
- `cache/contracts/api_design.md` when the callers are other programs.
- `cache/contracts/a_package_for_others.md` when people outside install the part, and call or extend it.
- `cache/concurrency/python_without_the_gil.md` when several threads call it.
