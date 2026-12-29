# Test a design before it's agreed: design version

Purpose
- Find the goals that break when something fails, and the decisions that nobody made, while both are still cheap to fix.

Use it when
- You're about to ask the owner to agree to a design, or to a change that's hard to undo.
- One choice helps one goal and may hurt another.
- Nobody but you has checked your design.

Don't use it when
- There is only a goal and a list of tools, or the goals say "reliable" and "fast", and nobody can say what would prove that wrong. There's nothing to trace yet. First write each goal as a scenario: what happens, under which conditions, and a response that somebody can observe. Then make the design concrete.
- The doubt is about one provider, data set or environment that nobody has tried. Have whoever builds it try it out. Another discussion can't show what the real thing does.
- The choice stays inside one part and is cheap to undo. One short trace with whoever builds it is enough.

Ask first
- What does this agreement commit us to, and can it be undone? That sets how much testing it deserves.
- Who would call something else a success? Ask each of them separately which failure they can't accept.
- When two goals pull apart, which one wins? If nobody accepts the loss without seeing it, trace both goals, and keep the choice open until the owner makes it.
- Which changes are expected? Which one would be extreme?
- Who gets the evidence that's missing, and by when? If nobody can, make the agreement conditional, or commit to a smaller step that can be undone.

What it costs

Choose the smallest test that answers the next decision.

| The situation | Enough | What it leaves out |
| --- | --- | --- |
| One known risk, one person who decides, easy to undo | Trace that one failure with whoever builds it and the owner | Paths that nobody brought up, and anything that has to be measured |
| A promise that every release could break again | A scenario with a check that runs again. Show that the check fails on a result that you know is wrong | Every case outside its inputs |
| One choice that's hard to undo, and goals that everybody agrees on | The steps below, for the goals that this choice can break | Needs of people that you didn't ask |
| Disputed goals, or several expensive choices that each touch several goals | All the steps below, with scenarios from the people who will use it and run it. An ATAM, if the choice is also hard to undo | What really happens in use |

Rules
- **Trace a failure through the design. Don't proofread it.** Reading shows what's there. Most risks are decisions that aren't there.
- **Somebody who didn't design it asks the questions.** The useful question is the one that the designer never asked. Best of all, take somebody who has to build from it. If nobody else looked, say so next to the result, so that the owner knows what the agreement rests on.
- **Behavior that nobody chose is an open decision.** When you know what happens, ask: "Did somebody choose that, or does it just follow from how it's built?"
- **To find a tradeoff, take one property and name every goal that hangs on it.** If they pull in different directions, write down which way each one goes, and let the owner choose. Look at how much gets logged, at one database for everything, and at a local copy that may accept work.
- **Judge against ranked goals only.** Until they're ranked, write down what the design does, without a verdict.
- **A trace can prove a promise wrong. It can't prove it right.** Speed, recovery time and two people at once need a measurement, a rehearsal or a test. Put them on a list of things to try.
- **A sound choice is sound while its assumptions hold.** Write them beside it. When one changes, judge the choice again.
- **Go as deep as the design does.** A rough calculation is enough when that's all the detail there is. When the basics aren't known, the finding is "not decided".

Steps
1. Write each goal as a scenario. Add changes too: the expected ones, and one that's extreme. They bring out what the design silently assumes.
2. Rank each scenario high, medium or low, twice: how much the owner needs it, and how hard it is to reach. Begin with the ones that are high on both.
3. Trace each one through the parts. Name who acts, what gets written, what is saved together and what a person sees. Then stop it halfway, and look at what's left behind.
4. Ask the questions that belong to the goal:

| Goal | Questions |
| --- | --- |
| Correct data | Does every writer go through the rule? Are the check and the write one step? What happens to the records that depend on one that goes away? |
| Keeps working | What fails, who notices, how long does it last, and what do people see meanwhile? Has anybody ever watched the recovery work? |
| Protected | Is there one way in, even for support and repairs? What gets logged, in how much detail? What happens when the log can't be written? |
| Fast | What runs while a person waits? How does that work grow? |
| Easy to change | For each change in step 1: what has to change, and in how many places? |

5. When a contract is concrete enough to use, ask whoever builds it to write the calls for the top scenarios. Don't help. Every place where they get stuck is a gap in the design.
6. When other people's needs could change the design, ask those who will use it and run it for their own scenarios. If one ranks high and isn't on your list, trace it too.
7. Group the risks that share a cause. Say which goal each group threatens, in the owner's words. Take the open decisions to the owner.

What to write in the design

Write each finding once, in the HLD or in the SDD of its part, and point to it from everywhere else.

| Finding | What it is | What it needs |
| --- | --- | --- |
| Risk | A decision that threatens a goal. Nobody made it, or nobody knows its effects | The decision, what happens to the goal, and why |
| Non-risk | A sound decision | The same three, and the assumptions it rests on |
| Sensitivity point | A property that one goal hangs on | The property, the goal, and the change that would break it |
| Tradeoff point | A property that two or more goals hang on | Each goal, and which way it moves |

- Every sensitivity or tradeoff point leads to a risk or a non-risk. A point whose value isn't chosen yet is a risk.
- Every open decision names who makes it, and what has to wait for it.
- Every thing to try names who tries it, by when, and which result would change the design.

What to look for in a plan
- It adds a writer, a way in, a copy or a longer wait to something that a finding hangs on. Judge that finding again before you say yes.
- It quietly settles a decision that's still open. Get the decision made first.
- It proves a rule about two people at once with a test that uses one connection.

Watch for
- "It depends on where it stopped." Nobody chose what gets saved together.
- "It logs an error." Who reads that log, and before when?
- An alert on one job of a worker. Its other jobs can stop, and nobody hears about it.
- A fallback that accepts work by itself. It keeps people going, and it's a second writer that can break the data.
- Every part passes its own check, and nobody tried the database that they all share.
- "The database is a sensitivity point." That's a component. Name the property: "every price change goes through Pricing".
- "Performance is a risk." There's no decision in it, so nobody can act on it.
- "Ordering is fine." Without its assumptions, that's only reassurance.
- A risk for every sensitivity point. It's a risk only for the values that fail the goal.
- The name ATAM on a review like this. An ATAM needs evaluators who aren't the designers, and scenarios from a wider group.

Example

A parcel service loads the next day's routes at night. Drivers open them at 6:00. Trace the load, and stop it halfway. Some of the findings:

| Finding | Written down |
| --- | --- |
| Sensitivity point | Whether the new routes appear all at once or one by one. Correct routes at 6:00 hang on it. Not chosen yet, so it's a risk |
| Risk, not decided | What happens to a parcel whose route the new load removes. It's on no route, so nobody delivers it. The load checks routes against each other, not against parcels |
| Risk, not decided | Who hears about a failed load before 6:00. The error sits in a log that nobody reads at night |
| Tradeoff point | One record for every scan. Lost parcels are easier to find, and loading a van takes longer. The owner has to choose |
| Non-risk | A database rule keeps a parcel off two routes, even when two planners work at once. Assumes one database, and that every change goes through Planning |

Done when
- Every goal that ranks high has a trace in which something fails.
- Each finding has all its parts.
- The owner has seen every tradeoff, and chose.
- Every open decision and every thing to try has a name and a deadline.
- The design says who asked the questions.

Then open
- `subjects/goals_that_can_be_checked.md` when a goal has no response that somebody can observe.
- `subjects/what_happens_when_it_fails.md` when a trace shows a failure that nobody planned for.
- `subjects/a_yes_that_counts.md` when the owner agrees within seconds, or leaves a tradeoff to you.
- `subjects/record_a_decision.md` for each choice, refusal or "not yet" that comes out of it.
- `cache/judging/which_one_fits_evaluating_an_architecture.md` when you're not sure how much testing it deserves.
- `cache/judging/atam.md` when the owner asks for an ATAM, or when goals are disputed and the choice is hard to undo.
- `cache/judging/evolutionary_architecture.md` when a risk can come back with every release.
