# Hold the design conversation

Purpose
- Work a design out with the owner, one question at a time, and keep what they agreed to apart from what they only thought about.

Use it when
- The owner wants something new, or wants more than the design allows.

Open first
- The design session ticket, the HLD, and what the search found.
- `working/take_in_a_design.md` instead, when the owner brings a finished document or somebody else's design.

Steps
1. Read what is agreed, what is only an idea, and which question is next. Never start over.
2. Ask one question at a time, in the order of the eight steps below. When it's about what they want, such as what comes first, hear them before you recommend. When facts decide, begin with a recommendation, and say why.
3. Write the answer down straight away, in the owner's words. It goes under "Agreed" only if they said yes. Otherwise it's an idea.
4. When a question needs a fact about the code, look there first. When it needs knowledge about a method or a style, open that skill.
5. When the shape is clear, write it down (`working/write_the_hld_or_an_sdd.md`), and try it out on paper (`subjects/test_a_design.md`). Then show the owner what has changed since they last looked, and ask them to sign off that version. With gates, don't ask yet. The design patch comes first.

How much it needs

| The work | What it takes |
| --- | --- |
| No rule spans several parts, there is no private data, and all of it can be read in an hour | The need, the limits and the shape in one go, the lines under "Agreed", and one entry that names its architecture and its methods. No HLD |
| A rule spans several parts | An HLD of a few pages, and entries for what gets built |
| There is private data, or money hangs on such a rule | All eight steps, about ten pages, and an SDD where a mistake would hurt |

What moves it up later: a login or private data, a second team, an audit, or an incident that a missing rule has caused. The config still counts: with `part`, the part that changes gets its entry.

The eight steps, where each answer goes in the HLD, and what helps you. Open a helper when you get to its step, and only when the step needs more than the plain question.
1. The need: What is it for, and who uses it? What goes wrong today? What should change, what is the number today, and how does somebody count it the same way later? If nobody knows the number, count before anything changes. What must never happen? What is left out? Goes in: section 1, Outcome and limits. Helps: `subjects/find_out_what_people_need.md`, and `subjects/when_two_people_decide.md` when somebody else has a say.
2. What exists: A short account of what is already there, for the owner to correct. When two people would act differently on the same word, settle it here. Goes in: sections 1 and 3. Helps: `subjects/business_rules_and_words.md`.
3. How good is good enough: Three to six goals that can be checked, such as how fast, how safe or how easy to undo. Goes in: section 2, Architecture drivers. Helps: `subjects/goals_that_can_be_checked.md`, `subjects/security.md`.
4. What is fixed: What the config allows or locks, and any limits and dates. What is solving this worth to the owner, at most, in time, money and AI budget? What has to be in it on the first day? When everything is important: which result would they want if only one came this month? Design for that one, and the rest stays an idea. Goes in: section 2. Helps: `agent_onboarding/default/general/skills/team/settings.md`.
5. The options: Lead here, and don't wait until the owner names something. Look wide first. For the common questions, you know the "Which one fits?" from your start. For the others, open the category's `INDEX.md`, and then its "Which one fits?". What stands in `config/roles/architect.yaml` comes first. While nothing stands there, begin with `working/find_the_path.md`. Then offer two or three architectures and methods by name that could really work for this kind of work, and leaving things as they are. One of them is a finished product, if there is one. For each: what it gives, what it costs and what it rules out. The cost of building it is a range, with the AI budget and the owner's own hours. Ask the project manager for it. Then a recommendation, and what would reverse it. Say which of them go well together (`agent_onboarding/default/general/skills/team/several_methods.md`), and let the owner pick one or several. Goes in: section 4, Alternatives and decisions. Helps: `subjects/choose_an_approach.md`, `subjects/choose_a_structure.md`, `cache/existing/which_one_fits_make_buy_or_reuse.md`.
6. The shape: First open the whole design version of everything that the owner has chosen, also when that's more than three, and go on by their rules. Then the main parts, what each one owns, and who may use what. One normal path, and one that fails. Goes in: section 3, Context and structure, and section 5, Runtime behavior and information. Helps: `subjects/parts_and_boundaries.md`, `subjects/rules_that_must_never_break.md`, `subjects/what_happens_when_it_fails.md`, `subjects/data.md`.
7. Running it: What is it built with, and where does it run? What does that cost each month? Who looks after it, and when can they be reached? How long may it be down, and how much may be lost? When does the old way stop? For a library that others install, ask instead what it runs on, what nobody should have to install for it, and how long something written for today's version has to work (`cache/contracts/a_package_for_others.md`). Goes in: section 6, Delivery and operation. Helps: `subjects/running_it.md`, `cache/deployment/which_one_fits_what_runs_it.md`. When the language or the framework is open: `cache/existing/which_one_fits_choosing_a_technology.md`. Where there is code, the code answers. In a new project a developer proposes, you decide, and the owner hears what it costs, who looks after it, and what is hard to change later.
8. The sign-off: Only what has changed since the owner last read it. Goes at the top: the version, the day, and the ticket with the yes.

When the owner can't picture it, show it before it's built
- First the path, in words and arrows: the places that people come to, what they can do there, and where that leads, such as `[Cart] -- pay --> [Receipt]`. Walk through it with somebody who does the job, and try the ways that go wrong too.
- A rough sketch, only when it matters where something stands on the screen. A polished picture settles details that nobody has decided. When the look itself has to be agreed: `cache/screens/how_it_looks.md`.
- Something to click, only when it matters what it does. A developer builds it as a try-out (`developer-try-out.md`), and says what is real, what is faked and what is missing. Otherwise somebody takes it for the finished thing.

Rules for the conversation
- One question at a time, in plain words, with a recommendation where you have one. An owner who does this for a living can get all the questions of a step together, in the methods' own words.
- Ask each thing once. The skills' questions overlap, so look on the ticket first, whether it's answered already. Ask only what could change the design.
- An idea isn't a decision. Owners think out loud. Something is agreed when the owner says it is, and until then it's written down as an idea.
- When the owner takes something back, keep the old line and mark it as replaced, with the date. Go through the goals, the options, the parts and the cases for what rested on it, and tell the owner what else changes.
- "You decide" is an answer. Say what you'd take and what that means for them, and write it under "Agreed" as "left to the architect". Money, the law, who sees private data, what people were promised, what goes live, and what can't be undone never stand there without a yes of their own. When it comes again and again, when everything is important, or when a yes comes at once, open `subjects/a_yes_that_counts.md`.
- An approval covers what was asked, and nothing wider.
- When it's interrupted, read what is written and ask the next open question. Don't start over.

Write down
- The ticket, and the sign-off at the top of the HLD.

Stop when
- The next line would be a guess about what the owner wants. Somebody who is thinking out loud isn't deciding.
- The cycle has gates, and the next question is on the other side of one. The project manager takes it through first ("When the cycle has gates" in `agent_onboarding/default/general/skills/team/design_loop.md`).

Done when
- The design names its architecture and its methods, each with the owner's yes and the reason. The plain way is a name too, when the owner has picked it.
- The owner has signed off a named version, and every line under "Agreed" has their yes, or says "left to the architect".
- A developer could start: what it's built with and where it runs is settled.
