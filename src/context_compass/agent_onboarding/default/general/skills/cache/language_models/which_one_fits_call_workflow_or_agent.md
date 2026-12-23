# Which one fits: How much of the work should a language model steer?

Purpose
- Give a language model no more of the work than it needs, and see what each step up costs.

Use it when
- Somebody says "Put an AI in it", "Can't the AI do that?" or "An assistant should answer our customers."
- A drawing has several agents in it, and nobody has tried a single call yet.
- A fixed row of calls to a model gets a new branch every week, or a case comes that has no way through it.
- An agent works, but it's slow or expensive, or it takes the same steps every time.

This is about a model inside the product. When outside parties with goals of their own can refuse or propose something, `cache/domain/which_one_fits_modelling_autonomous_agents.md` comes first.

The options
1. **No model** (the plain way). A rule, a query, a fixed text or a small program.
2. **A question with fixed answers.** A model says yes or no, picks from your list, or gives a level. Code does the rest.
3. **One call.** Everything it needs goes in, and one answer comes back.
4. **A fixed row of calls** (prompt chaining). Code makes one after the other, and checks in between.
5. **One that picks the way** (routing). The first step sorts, and code sends the case down one of a few fixed ways.
6. **Several at once** (parallelization). Different parts of the work, or the same question several times.
7. **An agent with tools.** The model picks the next step in a loop, until it's done or reaches a limit.
8. **Several agents.** One hands out parts of the work, and each of the others sees only its own part.

In 1 to 6, code decides what comes next. In 7 and 8, the model does. That is the big step, because the path can't be written down and tested beforehand any more.

Judge the plain way at its strongest. Work often looks like judgment until somebody writes the rules down. And most real work is a mix, so decide for each step, and not for the whole.

Ask first

| Ask | If the answer is | It points to |
| --- | --- | --- |
| Take ten real cases. How did a person decide each one? | The same few rules cover them | No model |
| | They had to read free text, or every second case was an exception | A model, for that step only |
| Is it a sum, a date, a limit, or something that one of your systems knows? | Yes | No model, also when the rest gets one |
| Can you list all the answers that are allowed? | Yes | A question with fixed answers |
| | No, something has to be written, or pulled out of a text | One call |
| Can you write the steps down before a case comes in? | Yes, always the same ones | A fixed row |
| | Yes, one of a few rows, and cases are easy to sort | One that picks the way |
| | No. What comes next depends on what the last step found, and nobody can say how many there will be | An agent with tools |
| Who notices a wrong result, and how soon? | A test, a second source or a person, before it does harm | Any of them |
| | Nobody, or weeks later | No agent. First put a check or a person in front of the effect |
| Can the work be split so that no part needs what another one finds out? | Yes, and it's too much for one, or being thorough counts most | Several at once, or several agents |
| | No, each step builds on the last one | A fixed row, or one agent |
| How long may it take, and what is one right result worth? | A moment, or a few cents | At most one call |

Where each one works best

| Option | Works best | A bad idea when |
| --- | --- | --- |
| No model | The rule is known, or a system has the answer. Sums and comparisons too. In one test, a model that got a table in its prompt answered 7 of 25 questions about sums and counts right. With code that computes, it was all 25 | The rules contradict each other, and nobody can maintain them any more |
| Fixed answers | Sorting, checking and flagging, many times a day | "None of these" isn't on the list. It then picks one anyway. Or you have a large labeled set, and the kinds never change. Then a small classifier of your own will do |
| One call | Pulling values out of a text, a draft, a summary, a translation. With the right facts and a few examples, it's enough for many uses | It has to look for something that you can't hand over beforehand |
| Fixed row | The parts are known, and each gets easier when it stands alone. A check in between stops a bad case early | An early step misreads the case, and nothing checks it. The later ones build on it |
| Picks the way | Clear kinds that need different handling. Or easy cases for a cheap model, and hard ones for a strong one | The kinds run into each other. Nobody sees a wrong turn later |
| Several at once | Parts that need nothing from each other. Or several opinions, when a miss is expensive | Somebody has to make one whole out of answers that contradict each other |
| Agent | The number of steps is open, each step shows whether it worked, and a mistake can be undone | The steps are the same every time. Or nothing tells the agent that it went wrong |
| Several agents | Broad search, independent parts, more text than one can hold. Or one that only checks what another made | Each step needs the last one, several write the same thing, or the work is short |

**More agents aren't better by themselves.** Measured with the same budget, 260 setups went from 81% better than one agent, on work that splits well, to 70% worse, on work in which each step builds on the last. The average gain was about zero. Where one agent alone got more than about 45 of 100 cases right, more of them mostly cost more than they brought.

What each one costs

| | Calls for one case | Time | What can go wrong that couldn't before | What you have to test |
| --- | --- | --- | --- | --- |
| No model | None | None to speak of | A case that the rule doesn't know | The rule |
| Fixed answers | A small one | The shortest wait | A wrong pick that looks certain | Labeled cases, and the threshold |
| One call | One | One wait | A wrong value in the right form. Another answer the next time | Real cases, each several times |
| Fixed row | One for each step | The waits add up | An early mistake travels on | Each step alone, then the row |
| Picks the way | Two or more | One wait more | The wrong way | The sorting by itself |
| Several at once | One for each part, and often one that joins them | The slowest part, then the joining | Answers that contradict each other | The joining |
| Agent | Open. Two at least for one action: one asks for the tool, and one answers | Open, until a limit | The wrong tool, wrong values, stopping too early, never stopping | The result, not the path. And the limits |
| Several agents | 3 to 10 times the tokens of one agent for the same work | Often longer than one agent | One knows what the other needs, and doesn't say it. Work done twice | Every chain that runs together, several times |

- **Mistakes multiply.** When each step is right in 90 of 100 cases, a row of four is right in about 66, as long as nothing checks in between.
- **An agent's price grows faster than its length.** Each turn sends everything before it again. Twice as many turns can cost nearly four times as much. A cache makes each repeat cheaper, but the growth stays.

What combines, and what clashes
- **The usual mix.** Code holds the case from start to end, and one or two of its steps ask a model. A rule takes out the clear cases before that.
- **An agent as one step** of a fixed row, with a check behind it.
- **A fixed row as a tool.** The agent decides when, and code decides how.
- **A person in front of the effect** goes with all of them.
- **Cheap first.** When a check can tell a failure, a cheap setting tries first, and only the failures go to a stronger one.
- **Clash:** an agent, and a promise to the second or to the cent. Its number of steps is open.
- **Clash:** several agents, and one record or file that all of them write.
- **Clash:** agents cut by kind of work, such as a planner, a builder and a reviewer. Each handover loses what the last one knew. Cut by what a part has to know. One that only checks is the exception. It needs the result and an exact list of checks, and little else.

What would change the answer
- **One step up** takes proof: real cases that the smaller one got wrong, although it had the facts. Before that, try clearer instructions, examples, a stronger model or more thinking. All of these are easier to take back.
- **From a fixed row to an agent.** More and more cases leave the row, and each new branch breaks an old one.
- **From an agent back to a row.** Its traces show the same steps nearly every time. Write those as code, and leave the model the one that differs.
- **From several agents to one.** They wait for each other, or a summary leaves out what the next one needs. One agent that loads instructions and tools only when it needs them can do a lot of what used to take several. Merge one at a time, and run every case more than once. What breaks may show only every second time.
- **Down to a rule.** The cases have shown what the rule is.
- **A new generation of models.** What had to be split a year ago may fit into one call. Try the smaller option again. Two providers have had an interface just for questions with fixed answers since autumn 2026. Look for "decisions" in their documentation.

Then open
- `cache/language_models/a_language_model_inside.md`: every option from 2 on. The architect, the developer, the project manager and the design engineer each have a version.
- `cache/language_models/test_a_models_answers.md`: the cases that decide between two options.
- `cache/language_models/tools_for_a_model.md` (developer): an agent with tools.
- `cache/language_models/what_it_remembers.md` (architect, developer): it runs for long, or goes on after a stop.
- `cache/language_models/text_from_outside.md` (architect, developer): it reads what strangers wrote.
- `cache/language_models/answers_from_your_own_documents.md` (architect, developer): it answers from your files.
- `cache/processing/which_one_fits_processing_and_coordination.md`: no model, and the work has several steps.
- `cache/existing/which_one_fits_make_buy_or_reuse.md`: somebody may sell it ready-made.
