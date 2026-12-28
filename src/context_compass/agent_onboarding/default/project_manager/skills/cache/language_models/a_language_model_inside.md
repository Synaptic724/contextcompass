# A language model inside: planning version

Purpose
- Plan work whose result nobody can promise beforehand, and know when it's good enough to go on.

Use it when
- A piece depends on how good the answers of a language model turn out to be.
- The demo was impressive, and somebody wants a date for the rest.
- Weeks have gone into it, it still isn't good enough, and nobody has said when to stop.

## Don't use it when

- The model's step already runs within its bar, and only the code around it changes. That's an ordinary ticket.

## Ask first

- The architect: "Which number has the owner agreed to, and which mistake may never happen? How good are people at it today?" When that's still open, the architect asks the owner, before piece 2.
- The owner: "Who can judge an answer, and has time for it each week?"
- The owner: "How many rounds of improving do you want to pay for, before we stop and do it without the model?"
- The developer: "What do we need from others: real cases, access, an account, a yes to the data that goes out?"

## The rules that make it what it is

1. **Promise the day of the decision, and not the result.** "On the 14th you'll know whether it's good enough" can be kept. "On the 14th it sorts the mails" can't.
2. **The bar is agreed before the first result.** Whoever has to say yes later agrees to it in writing. It may move after the first runs with real cases. Before it runs along on live ones, it's fixed. A bar that keeps moving is a common reason for a late start.
3. **What others owe goes first.** The building is rarely what takes longest. Getting at the data, the time of the people who judge, and the last yes are.
4. **The plain way is a piece of its own, and an early one.** With it, a day without the model hurts nobody, and stopping is a real choice.
5. **Rounds have a budget and an end.** Each round changes one thing, runs all cases, and leaves a line with the result.

## How to run it with this team

**Plan.** These pieces, in this order:

| Piece | It ends with | Go on when |
| --- | --- | --- |
| 1. The cases | 20 to 50 real ones, each with the right answer and the reason | Two people who know the work agree on the answers |
| 2. One try, with a strong model and a single call | How many are right, and which mistakes there are | It's near the bar. If it's far below, ask for less, or take the plain way |
| 3. The path around it | It works from start to end, with a person in the model's place. A refused answer and a day without the model have their way too | The developer has shown both |
| 4. Rounds of improving | One line for each round | It meets the bar. At the end of the budget, the owner decides |
| 5. Running along | It answers live cases, and nobody acts on it. The same people judge it and today's way | It holds the bar there too |
| 6. A few, then more | First the kinds of cases that it did best, with a person looking at every one. Then fewer looks | The owner says yes to each step (`team_onboarding/default/software_development/general/team/release_loop.md`) |

- **Get ready.** The ticket for a round names the one thing that changes, the cases, and the last result. A new wording for the instructions is a change like any other. It gets a ticket, a second look and a run of the cases.
- **Look.** Report it as cases, and never as a percentage of work: "41 of 50 right. The bar is 45. None of the forbidden mistakes." Read the wrong ones, not only the number.
- **Replan.** Estimate the next round, and not the rest. When the budget is used up, put three ways to the owner: a smaller question for the model, more rounds, or the plain way.
- **Close.** One person says yes or no, with the result beside the bar. Write down which version it was, and who looks after it from now on.

## What changes for the other roles

- Architect: settles the bar and the forbidden mistakes with the owner, before piece 2.
- Developer: changes one thing in each round.
- Owner: judges the answers, or names somebody who does, with fixed hours.

## Watch for

- "80% on the first day." The last part is often most of the work.
- A demo with cases that somebody picked. Take them as they came in, also the messy ones.
- "Just a small change to the prompt", between two tickets.
- The security check and the yes to the data, planned for the last week.

## Done when

- Everybody knows the bar, today's result, the rounds that are left, and the day of the decision.
- It has held the bar on live cases before anybody acts on its answers.

## Then open

- `cache/language_models/test_a_models_answers.md` for who collects the cases, and who judges them.
- `subjects/forecasts_and_promises.md` when somebody wants a date for the result.
- `cache/risk_first/spiral.md` when the whole plan hangs on this one step.
- `cache/language_models/change_the_model.md` when the provider ends the model.
