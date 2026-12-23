# A language model inside: design version

Purpose
- Settle what the model may decide, what only code or a person decides, and what happens when it's wrong, slow or away.

Use it when
- A part of the product asks a language model to read, sort, write or answer something.
- The design says "A person checks it anyway."
- In the drawing, an arrow goes from the model straight to a refund, a message or a record.
- Somebody asks "What do we do when the AI is down?"
- Customers' data would go to a provider, which is the company that runs the model.

## Don't use it when

- It's still open whether this takes a model at all, one call or an agent. `cache/language_models/which_one_fits_call_workflow_or_agent.md` comes first.
- Only the team works with AI agents, and the product has no model in it.

## Ask first

Bring ten real cases, and ask about those.

| Ask the owner | What the answer decides |
| --- | --- |
| "Which mistake would be the worst? Who gets hurt, and when would they notice?" | What code has to make impossible, and where a person looks before it counts |
| "What may happen without anybody looking?" | The effects that code may carry out by itself, each with a limit |
| "What do people do on a day without it?" | The plain way beside it |
| "Who waits for the answer, and for how long?" | An answer while they wait, or one that comes later |
| "Which of these facts may another company see, and keep for some weeks?" | The fields that go out |
| "How many cases a day, and what is one right result worth?" | The ceiling for the price, and for the time that people spend on checking |
| "Will the people concerned know that a machine was involved?" | What the page or the letter says |

## What it costs

- **A price for every case.** It grows with the length of the text and with the thinking, and failed attempts cost money too. So ask for the price of a *right* result. The developer works it out from three real cases.
- **A few long cases carry the bill.** In one run, two of twenty made up 43% of it. Ask for the longest tenth by itself.
- **People's time,** for checking, and for judging cases before each change.
- **A set of real cases** that has to be kept, and run with every change.
- **A supplier that changes its product.** Models end, and prices and terms move.

## How it shapes the parts

**One part talks to the model.** It takes facts, and gives back a proposal in your own words. No other part knows the provider, the model's name or the instructions. The part that owns a fact still makes the change, and its rules hold as if there were no model.

**Who decides what:**

| What it is | Who decides |
| --- | --- |
| What a text is about, which values stand in it, a draft, a summary | The model proposes |
| Sums, dates, limits and rights. Whether something exists, belongs to this person, or was done before | Code, from your own data. Never the model, also when it offers |
| Effects that the owner has released, each up to a limit, such as refunds up to 50 dollars | Code, after its own checks |
| Everything else that can't be taken back, or that reaches somebody outside | A person, until the cases have shown that it can go alone. That step takes the owner's yes |
| Somebody's health, credit, insurance, home, work, schooling, legal matters or public support | A qualified person who may change it, before it counts. The large providers ask in their terms for a person who looks at it. One of them asks for exactly this, and wants the person concerned to be told. What the law asks isn't covered here, so send that question to the owner |

**When a person checks, design the check.** A name in a box protects nobody.

- **Ask rarely.** In a test with 1,053 people, about 17 of 100 stopped a dangerous step early on. After fifty questions, about 5 of 100 did. So code stops what is never allowed, lets through what does no harm, and asks about the rest.
- **Ask about the whole, and not about each step.** Users of one tool turned down 39% of whole plans, and 3% of single steps.
- **Show the effect and the source:** to whom, what exactly, how much, and the original text beside it. A smooth explanation by the model can make it easier to follow a wrong proposal.
- **Where it takes judgment, the person writes down a decision first,** and sees the proposal afterward. That doesn't keep them from following it, but it shows when they do. In a trial, analysts followed their agent in 86% of the choices, although a coin had picked what it preferred. Half would have been chance. Experience didn't protect them.
- **Give them time, the right to say no, and no trouble for it.**
- **Count how often they say no or change something.** When that never happens, nobody is looking, or nobody has to be asked.

**When it goes wrong:**

| What happens | What the design says |
| --- | --- |
| Nothing fits, or a fact is missing | "None of these" and "not there" are allowed answers, each with a way on. Otherwise it picks or invents one |
| It's wrong, and your data shows it | The proposal is dropped, and the case goes the plain way |
| It's wrong, and only a person can see it | Where they report it, how the effect is taken back, and who looks through the others like it |
| It refuses, gets cut short or breaks the form | That's no answer, and not a "no". Once more only where that can help, then the plain way |
| It's slow | What people see meanwhile, and from when on the answer comes later |
| It's away for a day | What goes on, where the cases wait, and who does them by hand |
| It gives another answer than before | The one that was saved first counts for this case |

## Rules

The developer has the same rules in the same words, each with its reason.

| Rule | What the design has to say |
| --- | --- |
| **The model proposes, and code or a person decides.** Whatever changes something, costs money or reaches somebody passes a check that doesn't ask the model | Each effect, its check, and who decides |
| **A right form isn't a right answer.** Hold what it says against your own data before anybody relies on it | What each value is held against. And which ones nobody can check |
| **Only a finished answer gets read.** Refused, cut short, broken, busy, blocked and silent each have a way on | The way on for each |
| **Ask once, save the answer, then act.** The same question can get another answer | Where it's saved, for how long, and which new fact is a reason to ask again |
| **Instructions, model, settings and form are one version.** They change together, after a review and a run of the cases, and go back together. Each answer keeps the version that gave it | Who may change them, who reviews it, which cases have to pass, and what happens to open cases |
| **Every run has limits that the model can't move:** calls, tokens, time and money | The longest wait, and the ceiling for a case and for a month. Other numbers are the developer's |
| **Only chosen facts go out.** Field by field, and with a number in place of a name where that's enough | The fields, who gets them, how long they're kept there, and who agreed |
| **The rest goes on without the model.** There is a plain way, or the cases wait where people can see them | The plain way, and who does it |
| **A yes covers what was shown.** When the recipient, the amount or the text changes, it takes a new one. No answer is a no | What the person sees, how long a yes holds, and what is read again after a long wait |

## Steps

1. Go through the ten cases with the owner: what comes in, what a person does with it, what comes out.
2. Take out everything that a rule decides. What is left is the model's step. Write it in one sentence: this goes in, that comes back.
3. Put each effect on a line of "Who decides what".
4. Walk the answers that hurt through the design: an invented value, a missing one, two things in one text, somebody else's data. Then the endings: refused, cut short, slow, away.
5. Choose the fields that go out. Look up what the provider keeps, for how long, and whether it stores answers unless told otherwise. As of December 2026, 30 to 55 days are usual. The owner says yes to that.
6. Agree with the owner on what is good enough (`cache/language_models/test_a_models_answers.md`).
7. Have the developer work out the price and the time of an ordinary case, the longest tenth, and a month.
8. Say who may change the instructions, and who looks at it.

## What to write in the design

- **HLD:** why a model, and the plain way that you held against it. What it never decides. Which company gets which data. What it costs in a month. What people do without it.
- **SDD, or the HLD when there is none:** the step with what goes in and what comes back, the table of who decides, the ways on, and what a person sees when they check.
- **Design entry:** only what must stay true, such as:
  - "No refund goes out on the model's word alone."
  - "An answer that isn't finished is never used."
  - "Every answer is saved with the version that gave it, before anything acts on it."
  - "Without the model, each mail reaches the service team."
- The wording of the instructions, the model's name and the settings aren't design, as long as the promises hold and the cases pass.

## What to look for in a plan

- One part calls the provider, and nothing outside of it uses the provider's words.
- The plan names every ending, also "refused", "cut short" and one that it doesn't know.
- Ask: "Which line stops an order that belongs to somebody else?" A form alone doesn't.
- The answer is saved before the effect, and a restart doesn't ask again.
- It counts the repeats that the provider's own library makes.
- The limits have numbers, and they stand in the settings.
- It lists the fields that go out, and what the log keeps.
- A test runs with the model switched off.
- Send it back when it rests on "the model always", on "we tell it never to", or on a setting that makes the answers equal. Current models have no such setting.

## Watch for

- **"We tell it never to do that."** An instruction is a request, and not a lock. Take the ability away.
- **"It's 97% right."** With 2,000 cases a day, that's 60 wrong ones, every day. Who are they, and who notices?
- **A check that nobody has time for.** Work out the number of cases for each person and day.
- **The summary becomes the record.** Keep the original, and a way from one to the other.
- **"No answer" that turns into "no".** A refusal or a timeout says nothing about the case.
- **An open case across a change.** It keeps the answer and the version that it has. New cases get the new one.

## Example

An online shop gets 400 mails a day about returns. The model reads one mail, and proposes the wish, the order number and the words that show it. Code looks the order up. It has to exist, belong to the sender, be at most 30 days old, and not be refunded yet. Up to 50 dollars, code refunds it, because the owner has set that limit. Everything else goes to the service team, with the mail beside the proposal.

- **The mail names two orders.** The model says "none of these", and the team reads it.
- **The order number is invented.** No order is found, or it belongs to somebody else. The team reads the mail.
- **The provider is away.** The mails go to the team's inbox, as before there was a model. Customers hear that an answer comes the next day.
- **Each week, the owner sees** how many refunds went alone, how many proposals the team changed, and how many customers complained.

## Done when

- Every effect has its check, and a name or a line of code that decides.
- Every ending has a way on, and somebody has gone through a day without the model.
- The owner has said yes to the fields that go out, to what may happen without a look, to the price, and to what is good enough.
- The person who checks knows how many there are in a day, and what they see.

## Then open

- `cache/language_models/test_a_models_answers.md` for what "good enough" means.
- `cache/language_models/text_from_outside.md` when it reads what strangers wrote.
- `cache/language_models/answers_from_your_own_documents.md` when it answers from your documents.
- `cache/language_models/what_it_remembers.md` when something outlives a conversation.
- `subjects/what_happens_when_it_fails.md` for silence and repeats.
- `cache/promises/suppliers.md` for the provider's terms.
