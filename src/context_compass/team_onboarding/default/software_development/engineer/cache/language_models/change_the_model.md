# Change the model: coding version

Purpose
- Move to another language model without a surprise: the same cases on both, every setting looked at, and a way back that works.

Use it when
- "This model will be retired on January 14", or the provider names a successor.
- A newer model is said to be better or cheaper, and somebody wants to switch.
- The answers have changed since the first of the month, and nobody on the team changed anything.
- A request that worked yesterday comes back with "model not found", or with an error about a setting.

## Don't use it when

- Only the instructions change. `cache/language_models/test_a_models_answers.md` is enough.
- The model is overloaded right now. Open `cache/language_models/a_language_model_inside.md`.
- It's the model that turns texts into numbers for a search. Those seldom fit the numbers of another one. Then all stored texts have to be worked through again (`cache/language_models/answers_from_your_own_documents.md`).

## What happens on the last day

That depends on who sells it to you. Two sellers can end the same model on different days.

| What happens | What you notice | Where, as of December 2026 |
| --- | --- | --- |
| Requests fail | An error | Anthropic, OpenAI, Amazon Bedrock |
| Another model answers under the old name, at its own price | Nothing. At best, the reply names the model | Many models in Google's Gemini interface. Pay-as-you-go deployments on Azure, unless you've switched that off |

- Some names move on purpose, such as those with "latest". Take one that the provider calls fixed. It doesn't have to have a date in it.
- Notice runs from six weeks to six months, and for a preview it's about two weeks (December 2026). Look up your exact name on the seller's page. Some sellers also give the last day as a field, so that the build can check it.

## What it looks like in code

One place holds everything that was compared together:

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class ComparedModel:
    """What was compared together goes out together, and goes back together."""

    name: str
    replies_as: frozenset[str]  # the names that the replies carried in the comparison
    instructions: str  # their version
    effort: str  # how hard it thinks
    max_answer_tokens: int


def is_stranger(model: ComparedModel, answered_by: str) -> bool:
    """Say whether a model has answered that nobody has compared."""
    return answered_by not in model.replies_as
```

- Ask `is_stranger` for every reply, and raise an alarm. Whether people still get that answer is a question for the design.

## Rules

| Rule | Why | What breaks without it |
| --- | --- | --- |
| **Go by the date for your exact name on the seller's page** | A policy isn't a date. One provider promises six months, and gave 92 days for two well-known models | The plan counts on weeks that aren't there |
| **Same cases, same checks, same judge for both** | Otherwise two things change at once | The new judge likes the new model, and that looks like progress |
| **First run the new one with nothing changed, and then tune** | You have to know what the model did, and what you did | Sentences that corrected the old model spoil the new one, and nobody sees why |
| **Save the old one's answers, times and token counts while it runs** | After the last day, there is nothing else to compare with | "It was better before", without any proof |
| **Set every setting yourself** | Defaults differ. A setting that the new one doesn't know is refused, or ignored without a word | It thinks less than before, because the default is lower |
| **Count the cost of a solved case, repeats included** | The same text can take a third more tokens. A weaker model needs more tries | The price list says cheaper, and the bill grows |
| **Keep using the old one while it's your way back** | One large seller can take a model that is on its way out from customers who haven't used it for 15 days | The way back is gone on the day on which you need it |

## What changes besides the answers

| What | How it shows | What to do |
| --- | --- | --- |
| Settings are refused: thinking switched off, a forced tool call, `temperature` | Error 400 | Go through the maker's guide for the switch, line by line |
| The same text has more tokens, up to 35% | Cut-off answers, and conversations that get shortened sooner | Count again, and raise the limits |
| Thinking counts toward the limit for the answer | An empty or cut-off answer | Leave room for it. Raise your own timeout too |
| It refuses other things | A success with nothing in it | Count refusals by kind of request |
| New reasons for stopping | Half an answer, taken for a whole one | Accept only the normal ending |
| How long texts are kept, and where they're processed | Nothing | Ask the owner before the first real text goes there |
| A conversation is open during the switch | The new model can't always read the old one's thinking. After going back, the old one reads its own again, and mostly not the new one's | Let it end on the old one, or test that case |

## Steps

1. **Plan.** Find every place that names a model: code, settings, nightly jobs, tests, the judge. Write down the seller, the exact name and the last day of each.
2. Count back from the last day: a while with both, the release, the comparison. That's your day to start.
3. Work from an account that uses the old one already. New ones often can't get it any more.
4. **Build.** Run the old one on all cases, and save everything. Then run the new one unchanged. Read each case that differs, also the refusals and the texts that give orders.
5. Tune, and compare again. The cases and the pass mark stay as they are.
6. Then let the new one run beside the old one on a part of the real requests, with the owner's yes. Its answers go nowhere, and it gets no tool that changes anything.
7. **Hand over** both results, what got worse, the time and the cost of each solved case, the way back, and the day on which that ends.
8. The switch is a release of its own (`team_onboarding/default/software_development/general/team/release_loop.md`). Move the traffic in steps, because a new model can have a limit for how fast it may grow.

## What a break looks like

- No error, another bill and another tone. Look at the name in the reply.
- The error rate is flat, and people get empty answers.
- Short texts are fine, and long ones break off.

## When to push back

- "It's only a name in the settings." Show a setting that is refused, or a case that has changed.
- The new one is worse where it matters, and the old one has months left. Newer isn't better at everything.
- There are no cases yet. They come first.

## Watch for

- A comparison in which two things changed at once: the model and the instructions, or the model and the judge. First the model alone, and then the tuning, each with a result of its own.
- Going back because of the calendar, and not because of a finding. The work began too late.
- What else the provider ends: stored instructions, test tools, and versions that you've trained. A trained one ends with the model that it's built on, or on a day of its own.

## Done when

- Every place that names a model is on the list, with its last day.
- The ticket shows old against new on the same cases.
- An alarm goes off when a model answers that nobody has compared.
- Somebody has tried the way back once.

## Then open

- `cache/language_models/test_a_models_answers.md` for the cases and for how many it takes.
- `cache/practices/release.md` to bring it to people.
- `cache/practices/update_a_library.md` when the client library has to change first.
