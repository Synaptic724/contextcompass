# Choose an approach: design version

Purpose
- Lead the owner to the methods that fit this kind of work, and say what each one would settle.

Use it when
- A category of methods is `open` or `choose` in the settings.
- A locked method fits this work badly.
- Somebody names a method, and can't say what it would settle.

Don't use it when
- The result, the rule and its owner are agreed, and the change is narrow. Go the plain way.
- A locked method fits. Open its skill, and do it properly.
- The question is how the system is divided, runs or connects. Open `subjects/choose_a_structure.md`.

Ask first
- The plain way is always one of the answers: a short requirement with examples, one named operation, and a check of the real result. Where people compete for the same thing, the operation has a guarded write. That's a write that can't go through on facts that have changed since the decision.
- Ask for one part at a time. Several rows can be true, and many parts need none.
- The table has the most common unknowns. Contracts, data, agents, threats, hard constraints, formal proof, generated code and pattern languages aren't in it. For those, open the `INDEX.md` of their category. When somebody wants an AI in the product, open `cache/language_models/which_one_fits_call_workflow_or_agent.md`.

| Ask | Lead with | The plain way is enough when |
| --- | --- | --- |
| When somebody did this last, where did they stop or ask for help? | User-centered design, if the route or the goal surprises you | These people and conditions were looked at before |
| How does it end after a refusal, a handoff or a lost reply? | Use cases, if nobody can say | A few examples cover every ending, and there's a way to find out what happened |
| Would two people who know the rule expect the same result? | Behavior-driven development, if they wouldn't. Settle pairs of cases that differ in one thing | The rule is decided, and checked where it takes effect |
| Does one word mean two things, so that people act differently? Do the same rules come back in other operations and change together? | Domain-driven design, if the people who know the rules have time | One shared operation states the rule, and the next expected change still fits in it |
| What stays the same thing while its state changes? | Object-oriented analysis and design, if several operations change it, or old messages about it come back | Each operation updates one stable record |
| Who has the facts to decide, and who can answer for it later? | Responsibility-driven design, if each part has only some of them | One operation has them all |
| Who needs the same judgment without changing anything, such as a quote, a report or a replay? | Functional design, for that judgment | One short operation owns it |
| Which one fact could rule out your first choice? | Risk-driven design: the cheapest test that settles it, while you can still switch | It was shown on the real path |
| Do several quality goals pull on the same parts? | Attribute-Driven Design, for those parts only | One structure already meets them all |
| Is it unclear what the calling code has to get back, and is another try cheap? | Test-driven development | The interface, the rule and the check are agreed |

What it costs

| Approach | What you pay | How it goes wrong |
| --- | --- | --- |
| The plain way | Little at first | The rule gets copied into the next operation, and the copies drift apart |
| User-centered design | Finding people, watching them, making sense of it | It shows that people are confused, not whether the saved result is right |
| Use cases | Agreeing the paths, and keeping them in step with the code | Written from guesses, they describe work that nobody does |
| Behavior-driven development | Time from the people who own the rule, and upkeep | The examples cover only what those people thought of |
| Domain-driven design | Time from experts, and translations between models | Built on guessed rules, it hides the guesses |
| Object-oriented analysis and design | Views that have to follow the code | The views agree with each other, and all miss a part that writes the same data |
| Responsibility-driven design | A rehearsal with the people who settle who owns what | A short job disappears behind a long chain of helpers |
| Functional design | Collecting the facts, often more work than the rule | The facts go stale before the write |
| Risk-driven design | A few chosen tests | Nobody named the risk that mattered |
| Attribute-Driven Design | The owner's time, and rounds of design | It looks certain, where one real trial would have settled it |
| Test-driven development | Many small rounds | Fast green tests answer the wrong question |

How it shapes the parts
- Choose for each part, or for each change. In one release, a customer's address can stay plain while pricing gets a model.
- Domain-driven design gives each part its own words, and a translation where two parts meet. Object-oriented design gives each lasting thing one owner for its changes. Functional design keeps the decision apart from the reading and the writing.
- No method guards a write by itself. Settle that separately, whichever one you choose.

Rules
- Name what's unknown before you name a method, so that the owner hears what it would settle.
- Offer the plain way every time, in its best form: the same rules, permissions, guarded write and failure checks as its rival. Otherwise the method gets credit for protection that the plain way should have had too.
- Two methods are rivals only when they'd settle the same question. Otherwise one can follow the other: watching people finds the need, a use case sets out the path, examples settle the rule. When the first has already given the answer, skip the second.
- An important rule needs a strong check, not a big method. If the database can enforce it for every writer, one guarded operation is enough.
- Size, traffic and regulation don't choose a method by themselves. They count when they change what can go wrong, or what has to be shown.
- Let the people who own a rule settle it before a model or a test fixes it. Without their time, don't start domain-driven design.
- Before you build a richer model, try one shared operation. Go further when the next agreed change still doesn't fit in one place.
- Settle early only what's expensive to reverse, such as a published interface or who may write the data. Leave the rest to whoever builds it, and to its tests.
- Say when you'll stop. It's enough when the serious risks were tested on the real path, and each quality goal has a way to be met and a check.

Steps
1. List the parts or the changes. Write next to each what nobody knows yet, or what keeps going wrong.
2. Where nothing is open, the part follows the methods of the whole. When there are none, write "plain".
3. For the others, write down two options: the method from the table, and the plain way in its best form.
4. Walk both through two real cases, the last ordinary one and the last exception. Give both the same facts and the same failures.
5. Take the smaller one that gets both cases right. If they tie, ask where the next expected change would land.
6. Show the owner both by name, with the trade-offs, your recommendation, and what would change it. When several methods go well together, offer them together, and let the owner pick.
7. When a locked method fits badly, say so once, with the reason and the goal that suffers. Show the owner the case and the smaller way. They can keep it, make an exception for one part, or change it. Until then, work within it, and do it properly.

What to write in the design
- For each part: the method or "plain", the question that it settles, and the case that decided it.
- The option that lost, and why.
- When it's done, and what would change the answer.

What to look for in a plan
- A plain part stays plain, without layers or models that the design doesn't ask for.
- No rule is written in two operations.
- Its tests aim at the agreed result, and turn no call between parts into a promise that the design doesn't make.
- A test with one caller isn't offered as proof that two can't collide.

Watch for
- One method for every part. Ask for the unknown behind each. If there's none, the name came first.
- A weak rival. The plain option has no guard and no failure checks, so it's bound to lose.
- A method that feeds itself: paths for every future case, views that nobody opens, a test that has become the project.
- "It's important" or "it will grow" as the reason. Ask what exactly would go wrong.

Example
- The owner of a tool rental shop wants domain-driven design everywhere.
- A customer's address is one record with one check. Plain.
- "Returned" means "back on the counter" to the clerk, and "checked and ready to rent" to the workshop. Each acts on it. Domain-driven design, for rentals only.
- Nobody knows what the clerk may say when a card payment gets no reply. A use case, for that path.
- The late fee has to be the same in a quote and on the bill. One function that only calculates.

Done when
- Each part has a method or "plain", and the reason names what was unknown.
- The owner has seen the plain way next to every method.
- You can say what would change each answer.

Then open
- `cache/people/which_one_fits_discovering_user_needs.md` for needs, paths and disputed rules.
- `cache/domain/which_one_fits_modelling_a_crud_application.md` when most of the work is storing and editing records, and `cache/domain/which_one_fits_structuring_business_logic.md` for where a rule should live.
- `cache/construction/which_one_fits_tests_and_object_responsibilities.md` for tests first or objects first.
- `cache/risk/which_one_fits_how_much_design.md` for how much to settle before building.
- The skill of the method that you chose, and `subjects/record_a_decision.md` to write it down.
