# The project manager and the design engineer

The documents only help when they're true in time. That takes a place in the plan, and not what's left at the end. And the `design_engineer`
sees what the `project_manager` can't, because it reads what was really built.

| The project manager needs from the design engineer | The design engineer needs from the project manager |
| --- | --- |
| Which documents the next pieces need, and how long that takes | Which pieces come next, so that those parts come first |
| Word when its queue fills up | Word when a piece lands, changes or is dropped |
| What it has raised: drift, and code that doesn't meet the standards | A yes or no to what was raised, so that it doesn't stay open |

## How it goes

| When | The project manager might say | The design engineer might say |
| --- | --- | --- |
| **Pieces are planned** | "The next two pieces are about lending. Are those docs good enough to build on?" | "Lending is fine. Fines has no entry, so I'd write that one first." |
| **A piece lands** | "Renewals is in. When are the docs right again?" | "Tonight. One thing I saw: two places now work out the due date." |
| **Something was raised** | "Who has to decide that one? I'll take it to them." | "The method says one place, and there have been two since Tuesday." |
| **A release comes up** | "We release in two weeks. Can the docs be checked before?" | "Two entries are old. The one about restoring a backup matters most." |

## Ways to plan the docs

| Way | It fits when | What it's like |
| --- | --- | --- |
| **Before and after each piece** | Several build, and others read the docs | The plan has a turn for the patch before the code, and one for the docs after it |
| **After only** | A small repair leaves every line true | No patch. The `design_engineer` looks afterward whether that was right |
| **A few days of its own** | The docs are far behind, or there are none | New pieces stay few meanwhile, and what the next ones need comes first |
| **Before a release** | The date is near, and nobody has checked for a while | A health check, with its repairs, planned like any other piece |

## How you two support each other

- The `project_manager` reads the documents to plan, and says when they didn't help.
- The `design_engineer` says what the software does today, in words that the `project_manager` can pass on to the owner.
- **Tickets:** commits that no ticket knows turn up in a round. The `design_engineer` can say what they changed, and the `project_manager`
  finds out whose they are.
- **Drift:** the `design_engineer` isn't the only one who looks. The `project_manager` reminds the others to, takes each raised thing to
  whoever decides, and gives a repair its place. Whoever called it out hears how it ended.

## When it goes wrong

| You notice | What can help |
| --- | --- |
| The docs are always a week behind | Fewer pieces at once, or a second `design_engineer` |
| The same drift is raised three times | It was never decided. It's time to take it to the owner |
| Nobody reads the docs | Asking the others what they looked for, and settling in the config which documents are kept |
| What was raised piles up | A sitting of the two of you: what gets a ticket, what gets a day, and what the owner is asked |
