# Finding defects

Something is wrong, or might be, and nobody is stuck. Some defects get reported. The more interesting ones are those that nobody has noticed yet, and every role sees
different ones.

## Who sees what

| Role | What it's likely to notice |
| --- | --- |
| `design_engineer` | A doc that says one thing and code that does another. Promises without a test. Drift from the methods |
| `engineer` | Code that only works by luck, a test that never fails, errors that get swallowed |
| `architect` | Two parts that both think they own something. A promise that nobody can keep |
| `project_manager` | The same complaint in different words. A piece that comes back again and again |
| `qa_engineer` | What happens at the edges, and what nobody has tried |
| `security_engineer` | What somebody with bad intentions would try |
| `platform_engineer` | What only shows when it runs: a queue that fills up, memory that grows, errors in the logs |

**Drift isn't always a defect, and it's worth calling out all the same.** A developer who sees that a design or a doc no longer fits what is there can tell the
`design_engineer`, and the `architect` when it's the design (`watching_for_drift.md`).

## How it can go

| | Who usually has it | Who can be alongside | What comes out of it |
| --- | --- | --- | --- |
| **Noticing** | Everybody, each from where they stand |  | A case: what was done, what came, and what should have come |
| **Was it promised?** | `project_manager`, from the design and the docs | `architect`, when nobody can say | A defect, a design that is wrong, or a wish |
| **The cause** | `engineer` | `design_engineer`, who knows what hangs on it | What sets it off, what makes it possible, and why nobody noticed |
| **The repair** | `engineer` | A second one, when it touches money, rights or stored data | It's gone, and a test would notice it |
| **Where else?** | `engineer` and `design_engineer` | `architect`, when it's a pattern | The other places with the same weakness, each with a ticket |
| **Closing it** | `project_manager` | Whoever reported it | They hear how it ended, and the ticket says what stays open |

## When it isn't a straight repair

| What happens | How the roles can deal with it |
| --- | --- |
| It only happens sometimes | The `engineer` saves what will soon be gone, and counts the cases. The `project_manager` asks whoever reported it for one more |
| The same one keeps coming back | A ticket asks why, with every report on it. Sometimes two wishes, or an old document, pull two ways, and the design needs one answer |
| The code does what the design says, and it's still wrong | The `architect` looks whether the design could keep its promise, or never thought of this case. When a promise changes, the owner decides |
| It isn't worth repairing now | A known fault: how to recognize it, a safe way around, and a day to look again. The owner agrees to live with it |
| Somebody could misuse it | The owner and the `project_manager` hear of it, and a public ticket doesn't say how while it can still be used |

## Ways to do it

| Way | It fits when | How the roles share it |
| --- | --- | --- |
| **One by one** | A few, and each one is different | `engineer`, in the order that the `project_manager` has |
| **A hunt** | Before a release, or when trust is gone | Each role looks for a day with its own eyes, and the `project_manager` collects |
| **Follow the drift** | The code has moved away from its methods | The `design_engineer` shows the places, the `engineer` checks which ones really break something |
| **Count in the data** | A rule says "never" or "always" | The `architect` names the rule, and the `engineer` counts how many of today's records break it |

## How the roles can talk with each other

- **Design engineer to engineer:** "This says that it can't happen twice. I don't see what prevents it."
- **Engineer to architect:** "The code does what the design says, and it's still wrong."
- **Project manager to everybody:** "What would you be embarrassed about if a user found it first?"

## What helps, and what gets in the way

| It helps when | It gets in the way when |
| --- | --- |
| A report has a real case | A report says "doesn't work" |
| The question is what made it possible | The question is who it was |
| Two alike lead to one look at the cause | The same repair is done for the third time |
