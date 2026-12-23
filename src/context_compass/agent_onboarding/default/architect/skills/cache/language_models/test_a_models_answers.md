# Test a model's answers: design version

Purpose
- Settle what "good enough" means when a language model's answers differ: which mistakes, how many, and which one never.

Use it when
- The owner says "The answers have to be right", and a language model writes them.
- You're about to write "95% correct" into the design, and nobody has said what the other 5% may look like.
- Somebody asks how many mistakes the model may make.

Don't use it when
- It's still open whether a model belongs there. Open `cache/language_models/which_one_fits_call_workflow_or_agent.md`.
- The number is only about time or cost. Then `subjects/goals_that_can_be_checked.md` is enough.

Ask first
- "Show me three answers that would annoy you, and one that would do harm." Sort what comes into annoying, harmful and never.
- "Which is worse: that it acts when it shouldn't, or that it doesn't act when it should?"
- "How often does this go wrong today, when people do it?" Without that number, nobody can say whether the model's number is good.
- "What should happen when it isn't sure?" It needs a way out, such as handing the case to a person.
- "Who can tell a right answer from a wrong one, and has time for that every week?" When there is nobody, you can't promise a share of right answers.

How it shapes the parts
- An annoying mistake gets a share. A harmful one gets a small share, and a check before the answer goes out. A "never" gets a guard in the code that every answer has to pass. The model itself is never that guard.
- Let a program compare the answer with your own data wherever it can, such as the order number or the day. What it can compare, nobody has to estimate.

Rules
The developer works by these in the same words.
- **Compare with what is live, on the same cases, with the same checks.** A number by itself says nothing.
- **A program checks what a program can check. A model judges only the rest,** and only after its verdicts were held against a person's.
- **Test both directions: where it should act, and where it shouldn't.**
- **What must never happen is prevented by code. A test can only find it.** 50 clean runs still leave room for a failure in 6 of 100.

What to write in the design

A parcel service lets a model answer "Where is my parcel?":

| Mistake | Example | Promise | How it's seen |
| --- | --- | --- | --- |
| Annoying | The answer is right, and far too long | At most 10 in 100 | A sample that somebody reads each week |
| Harmful | It names a wrong day | At most 2 in 100, and fewer than today | A program compares it with the delivery plan |
| Never | It promises money | None | A guard holds the answer back before it's sent |
| No answer | It refuses, stops halfway or takes too long | At most 3 in 100, and a person takes over | A count of its own, because no error shows it |

- With each number: who agreed to it, and how many cases it rests on. 45 right out of 50 can mean anything from 79% to 96%. 180 out of 200 means 85% to 93%.
- What a new version has to show before it goes out: at least as good as the live one on the same cases, and no new kind of harmful mistake.

What to look for in a plan
- The cases come from real use, and a person who knows the subject has confirmed the verdicts.
- The live version runs on the same cases first.
- A second model judges only where a program can't, and the plan says how it was held against a person.
- A refused, cut-off or unreadable answer counts as a failure.
- Each "never" has its guard, and a test in which a stand-in gives exactly the forbidden answer.

Watch for
- One share for all mistakes. The harmful one hides among ten annoying ones.
- A pass mark that can't be shown with the cases there are.
- A score from a public test. It helps to pick candidates, and says nothing about your cases.
- "The new model is so good that we can drop the guard."

Done when
- Each kind of mistake has an example, a number, and somebody who agreed to it.
- Each "never" has a guard.
- The design says what a new version has to show.

Then open
- `subjects/goals_that_can_be_checked.md` for the numbers themselves.
- `subjects/rules_that_must_never_break.md` for each "never".
- `cache/language_models/a_language_model_inside.md` for what the model may decide at all.
- `cache/language_models/text_from_outside.md` when strangers can write what it reads.
