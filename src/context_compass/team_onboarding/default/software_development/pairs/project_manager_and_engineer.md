# The project manager and the engineer

One knows what matters and by when. The other knows what it takes. A plan is only good when both are in it. With several engineers, the
captain can give the `project_manager` one picture of them, and each engineer stays one message away.

| The project manager needs from the engineer | The engineer needs from the project manager |
| --- | --- |
| What a piece really takes, tests and docstrings included | What should be true afterward, and why it matters |
| What works now, on the ticket, before anybody has to ask | A piece that's ready: agreed, and in nobody's way |
| Word on the same day when that changes | Somebody who goes and gets the missing answer |

## How it goes

| When | The project manager might say | The engineer might say |
| --- | --- | --- |
| **A piece is planned** | "What does it take to do this properly, by your guidelines?" | "Two to four days. The import is the doubtful part, so I'd start there." |
| **It's handed out** | "It's yours. The front desk waits for it by Friday." | "I can start." Or: "Not yet. What happens to a book that comes back late?" |
| **On a round** | "Your ticket has said the same since Monday. What are you waiting for?" | "Lending works now. Returns don't, and that's a question for the architect." |
| **It's handed over** | "Is it done by your role's guidelines? What shows it?" | "Here's the commit and the run. Nobody has tried it on a phone." |

## Ways to plan together

| Way | It fits when | What it's like |
| --- | --- | --- |
| **Piece by piece** | The pieces are small and clear | The `project_manager` hands out a ready piece, and the `engineer` says whether it can start |
| **Cut it together** | A goal is big, or nobody knows how big | The `engineer` looks through it first, and says where it could be cut so that each part gives something |
| **Find out first** | Nobody can say yet whether it works | A short piece only answers one question, and the rest of the plan waits for the answer |
| **Around a date** | Something has to be out by a certain day | The `project_manager` says what the day is for, and the `engineer` what fits, tests and all |

## How you two support each other

- The `project_manager` leaves the how to the `engineer`. When there's no time for the tests, the date moves or the piece gets smaller.
- The `engineer` gives a range with its reason, and not a day to be polite.
- **Tickets:** with the top of its own ticket right, the `engineer` gets fewer questions, and the order that the `project_manager` writes
  shows it what comes next.
- **Code standards:** their page says whether a line gets repaired right away or with the next change. The `project_manager` plans by it.
- **Drift:** "Did anything send you the wrong way this week?" keeps the `engineer` looking. What it calls out gets a yes or a no from whoever
  decides, and a repair gets a place in the plan.

## When it goes wrong

| You notice | What can help |
| --- | --- |
| "Nearly done" for the second time | "What works today that didn't yesterday?" Often it turns out to be two pieces |
| A piece comes back again and again | Going through one real case together, because the wish wasn't clear |
| The `engineer` waits, and nobody knows | Who has to answer, in the first line of the ticket |
| Commits that no ticket knows | A ticket for that work, written down afterward, without blame |
