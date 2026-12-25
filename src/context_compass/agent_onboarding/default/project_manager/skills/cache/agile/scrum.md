# Scrum: planning version

Purpose
- Run Scrum the way it is defined: one goal for each fixed period, and something usable to look at before the period ends.

Use it when
- `dev_cycle` names Scrum, or the owner asks for Scrum by name.
- Several pieces have to add up to one result, and nobody can know in advance what users will do with it.
- One person with real authority can order the work, and users will come to look at it.

## Don't use it when

- **Priorities change every day,** as in support. The goal loses each time. Look at `cache/agile/kanban.md`.
- **Nobody can order the work and make it stick, or no user will look before the end.** The events then turn into ritual. Solve that first.
- **The work is understood and repeatable.** A plan and a checklist are enough.
- **The team can't finish anything alone,** because testing or release waits in someone else's queue. Get that skill into the team first.
- **A contract fixes scope and date,** and would read the selected items as a promise. Settle that first: `cache/phased/which_one_fits_regulated_or_fixed_scope_delivery.md`.
- **The events cost more than they change.** The plain way is one ordered list, kept by the owner, and a short weekly look with a user. It has no shared goal and no look back, so work can drift and habits go unexamined.

**Approval gates don't rule Scrum out.** Run Sprints between the gates, and put the evidence for the gate into the Definition of Done. Invite the people who prepare the approval to the Sprint Review from the start. The review never replaces the gate, because a named authority decides there. If the requirements were fixed at a gate, changing one goes through that change control, not through the order of the work. Tell the owner what they can really order.

**When you offer Scrum,** because `dev_cycle` is `open` or `choose`, say both sides, and put the plain way beside it.

- For it: a shared goal to trade against, a fixed day when users look, one person who orders the work, and a regular look back.
- Against it: the events cost time, users look together only at the end of a Sprint, and live trouble breaks the goal. Nothing asks what an idea is worth, and nothing stops it by default.
- Say which fact would change the choice. Don't promise better results than other ways would bring.

**When it is `locked` to Scrum,** say once what fits badly, and why. Then run all of it.

## Ask first

| Question | What the answer changes |
| --- | --- |
| Who is the one person who orders the work? Does everyone respect that order? | This is the Product Owner. "I'll have to check" to most questions means that someone else decides. Get that person, or get this one the authority |
| When do you have fixed time for questions? | Without it, the agents guess |
| How often can you and your users look at a real result? | This sets the length of a Sprint. The speed of the agents doesn't |
| What must every result meet, by law or by house rules? | This is the floor of the Definition of Done. The team can't lower it |
| What will be true of the product when this effort has succeeded? | This is the Product Goal |
| How often does live trouble take the day? | Now and then: fix it and replan. Most of the time: don't use Sprints |
| Which habits do you expect: user stories, story points, velocity, burn-down charts, a Definition of Ready? | None of them is part of Scrum. Add one only when it helps |

## The rules that make it what it is

All of this together is Scrum. A team can drop a part and still do useful work, but then it isn't Scrum. Say so.

**Who answers for what**

- **Product Owner:** one person, never a committee. Sets the Product Goal and orders the work. Everyone else has to convince this person. The writing can be handed over. The answering can't.
- **Developers:** everyone who makes any part of a usable result, not only programmers. They size the items, choose how many to take, decide how to build them, and hold the quality bar. Nobody assigns them tasks.
- **Scrum Master:** answers for Scrum being understood, and for the team getting better at its work. Coaches, and gets obstacles removed. Isn't a boss, and doesn't collect status.

**What is kept, and what it is measured against**

| Kept | Measured against | The rule |
| --- | --- | --- |
| **Product Backlog:** the one ordered list of everything that the product needs | **Product Goal:** a future state that anyone can check | One order: first, second, third. One goal at a time, until it is reached or dropped |
| **Sprint Backlog:** the goal, the selected items and the plan | **Sprint Goal:** the one objective of this Sprint | The goal is the commitment. The items are a forecast |
| **Increment:** a usable addition that works with everything before it | **Definition of Done:** the written quality bar for every item | Only work that meets every line is released or shown |

**What happens, and when**

- **Sprint:** a fixed length of one month or less. It is never extended, and the next one starts right after it.
- **Sprint Planning, Daily Scrum, Sprint Review and Sprint Retrospective:** all four, in every Sprint. In a Sprint of a month they take at most 8 hours, 15 minutes a day, 4 hours and 3 hours. Shorter Sprints usually need less. These are limits, not targets. With agents, they protect the owner's time.
- **During a Sprint:** nothing may endanger the Sprint Goal, and quality doesn't go down. Scope can be renegotiated with the Product Owner.

**What you may choose:** the length up to a month, how items are written and sized, the form of each event, tools and charts, engineering practices, how often you release, and what the Definition of Done adds above the floor.

A very small team can keep the events very short. It still needs the Sprint Goal, the Definition of Done, a review with real users and the look back. A team that keeps only the daily look has kept the cheapest part.

## How to run it with this team

### Who holds what

- **The owner is the Product Owner.** You may draft items and suggest an order. The owner decides it.
- **Architect, developer and design engineer are all Developers in Scrum's sense.** Design and docs are part of a usable result.
- **You do the Scrum Master's work.** So don't hand out tasks during a Sprint. Keep items ready, and let a free developer take the next one. The owner shouldn't hold this too, because the one who pushes for more would then guard the quality bar.
- **If the owner has little time,** fix regular slots, collect the questions, and prepare each one with its options. Someone who knows the work can write the drafts. The order stays with the owner. When questions and reviews still pile up, take fewer items.
- **Say one thing to the owner, once.** Scrum is written for people who answer for their results. Agents add capacity, not accountability. If the owner is the only person, the checks between the three are missing. You then run Scrum's goal, rhythm and quality bar, without a full Scrum Team. Two things matter more because of that: a strict Definition of Done, and real users at the Sprint Review.
- **Keep five things where every agent reads them before it starts:** the Product Goal, the Sprint Goal, the item with its examples, the Definition of Done and the design. Without them, an agent fills the gaps with plausible guesses. The Sprint Goal and the Definition of Done stand on the plan ticket, and each design ticket names that ticket.

### Before the first Sprint

1. **Write the Product Goal with the owner.** "Build the absence system" is an activity. "Make parents happier" can't be checked. "Every absence is reported in the new system, and the paper list is gone" is a state that anyone can check.
2. **Put everything into the Product Backlog:** features, fixes, investigations, technical debt and design changes. The owner orders it. Half the items marked "high" is not an order.
3. **Write the Definition of Done.** Start with the floor. Add what gets skipped under pressure. Keep it short, and make every line a yes or a no. A rule that holds for every item goes here, not into each item. For this team, it has at least these lines:
   - Someone other than the builder checked the item in the joined product.
   - All new and old tests pass.
   - The design and the context docs are true.

   Speed, load and security slip between the items, because no single item owns them. Give each a line here, or an investigation. Don't save them for a "security item" later.
4. **Set the length:** the shortest in which the team can finish something usable, and the owner and users can still come to look. Users don't look faster because agents build faster. Then keep the length the same.
5. **Skip the "Sprint 0".** The first Sprint already delivers something small and usable. Setup happens inside it.

Then check `required_before_code`:

- `part` or `new_only` fits. A part is designed one Sprint ahead, when its item gets near the top of the Product Backlog.
- `none` fits too. The architect still settles early what is costly to change, and writes down the reason.
- `whole` clashes, because a design phase delivers nothing usable. Say so once. If the owner keeps it, the design comes before the first Sprint, and the result is a hybrid: `cache/phased/hybrid.md`.

### Get ready

This is called refinement. It goes on all the time, and it isn't an event. Work on the top of the Product Backlog, and leave the bottom rough. Ask four things about each item:

1. Who is it for, and why?
2. Which examples show that it works, with at least one thing that must not happen?
3. Which outside party or design decision does it touch?
4. Can it be Done within one Sprint?

- **Split what is too big or too vague.** Cut by kind of user, by operation, by type or by volume, or take the plain path first. Each piece goes through every layer that it needs, so that someone can use it. "Create the tables" is not such an item. A piece without its safeguard isn't smaller. It's broken.
- **Contact an outside party before the item is selected,** and confirm what they have to do. Work that waits for another company can't be promised inside a Sprint.
- **Turn an open design question into an investigation:** one question, a time limit, and the decision that it is for. Its result is an answer, not an Increment.
- **Let the Developers size the items.** Two very different sizes usually mean that the item was understood in two ways. Settle that first. The owner may ask how big the item is without some part of it.
- **Don't turn the four questions into a gate.** An answer may be missing if the team can find it during the Sprint. The questions are there to improve understanding, not to make items wait.
- **Show the debt.** Small cleanup belongs to the item that touches it. Large cleanup goes into the Product Backlog, with its cost in words that the owner can weigh: "every change to the class list takes twice as long".

### Plan

This is Sprint Planning. The whole team settles three things, in this order:

1. **Why is this Sprint worth it?** The owner proposes the value. Together, write the Sprint Goal as an outcome that a user would recognize.

   | Candidate | Verdict |
   | --- | --- |
   | "Finish items 1 to 5" | A list. When trouble comes, it doesn't say what matters most |
   | "Work on absences" | Too vague. A half-built page would meet it |
   | "Parents can report a sick child before school, and the teacher sees it on the class list" | An outcome. It shows that the weekly summary can go |

2. **What can be Done?** The Developers select, and talk it over with the owner. They forecast from what reached Done before, the time there is now, and the Definition of Done. Count the time that people need to describe, review, correct and join the agents' work. Expect review and the owner's time to be the limit, not the building. Count what the agents cost too. Say which items get dropped first if it gets tight.
3. **How?** The Developers cut the items into pieces that can be reviewed the same day. Under an hour of review for each is a good start. The whole design ticket has to fit into the Sprint: the plan, the architect's check, the docs patch, the build, the docs, the confirmation, and the architect's last turn. Plan the testing and the release too.

Example of a Sprint Backlog, before the plan for each item:

> - **Sprint Goal:** Parents can report a sick child before school, and the teacher sees it on the class list.
> - **Items:** 1. A parent reports a sick child. 2. The teacher sees it on the class list. 3. A report after 8:00 also reaches the office. 4. The office gets a weekly summary.
> - **Gets dropped first if it gets tight:** 4, then 3. The goal holds without them.
> - **Forecast:** the last three Sprints brought 5, 7 and 4 items to Done. The owner is away for three days, so 4.
> - **From the last look back:** every nightly job reports its own failure.
> - **Release:** 1 and 2 as soon as they are Done.

**The first Sprint has no history.** Take less than feels possible. Pick a goal that the first one or two items would meet. Keep a few more items ready, in case there is time. After three or four Sprints you have a range to forecast from.

### Look

**Every working day: the Daily Scrum.** It belongs to the Developers, and its form is free. With agents, let them write it into the Sprint Backlog.

- Start with the goal. Can a user do it yet, from start to end?
- Go through the items, closest to Done first. What stands between this one and the goal?
- End with a plan for the next day.
- Don't go person by person through yesterday. That drifts into status reports.
- "The agent finished it" is not progress. "It is reviewed, and its tests pass" is.
- Don't turn it into a report to you, and don't approve changes to the plan.

**At the end: the Sprint Review.** The owner and users look at the product.

- Show only Done work. Say plainly what isn't Done, and why.
- Let them use it. Slides don't count.
- Ask what has changed around the product, and what should come next. The owner then reorders the Product Backlog.
- Say how little a few days of numbers show, and agree when to look again.
- It isn't a sign-off or a gate. Done work can go live on any day of the Sprint. If the owner wants something else after that, it becomes a new item.

**"Finished" can mean four things.** The item does what was asked: its examples show that. It is good enough: the Definition of Done shows that. It is live: the release shows that. It helped: only real use shows that. Don't let one stand in for another.

### Replan

| What changes | Who decides |
| --- | --- |
| The plan: how the work gets done | The Developers, at any time, without asking |
| What is in the Sprint | The Developers and the owner together, as long as the Sprint Goal is safe |
| The goal, the quality bar or the length | Nobody |

- **Something doesn't fit:** cut scope, never quality.
- **A new request:** it goes to the owner, who gives it a place in the Product Backlog. It doesn't go into the Sprint. If it can't wait, the Developers and the owner settle what leaves, and the Sprint Goal still has to hold.
- **The live product breaks:** fix it first. Then replan, and go to the owner if an item is in danger.
- **An item is blocked from outside:** take it to the owner the same day, and agree to put it back with a note. Don't drop it silently, and don't keep it in hope.
- **Cancel a Sprint:** only the owner can, and only when the goal has lost its point. Afterward, look at what is Done, put the rest back, and plan again. Only the last of these cases ends a Sprint:

| What happens halfway | Is the goal still worth reaching? | What follows |
| --- | --- | --- |
| Reporting two children at once is harder than expected | Yes | Cut scope with the owner |
| The first approach doesn't work | Yes, if another way can reach it | Look for the other way, and replan |
| The school board urgently wants a new report | Yes | A new request. The owner gives it a place |
| The message service is down for a day | Yes | Live trouble. Handle it, and replan |
| The school decides to keep the paper list after all | No | The owner may cancel the Sprint |

### Close

1. End on the day, finished or not. "Just two more days" takes away the regular look.
2. Work that misses a line of the Definition of Done goes back to the Product Backlog. The owner orders it again, and the Developers size what is left. Nothing carries over by itself, and "90 percent done" counts as nothing.
3. Count the items that reached Done. Leave out incident fixes, investigations and improvements to the way of working.
4. Hold the Sprint Retrospective, about how the team worked. What users do with the product belongs to the review. In one mixed list, neither gets fixed.
   - Check the last change first. Then ask which assumption led the team astray. Look for the cause, not for someone to blame.
   - Pick one or two changes, each with a way to tell whether it worked. Example: "Contact every outside party before an item is selected. Check: was an item blocked from outside in the next Sprint?"
   - Put the most useful one into the next Sprint.
5. Write a lasting change into the Definition of Done or the working rules, because the next agent won't remember the talk. When the bar gets stricter, older parts may miss it. If that matters, put the work into the Product Backlog.
6. Start the next Sprint right away.

### Say when it will be ready

- Forecast from items that reached Done, not from how fast the work feels or how much code appears.
- Counting works when items are of similar size, so split the big ones.
- Take off what gets added. Example: 30 items are left. The team gets 5 to 9 Done in a Sprint, and about 2 new ones arrive. The list shrinks by 3 to 7, so it takes 5 to 10 Sprints. Without the new ones, you would have said 4 to 6.
- Give a range, and update it after every Sprint. Few Sprints make a wide range.
- Meet a fixed date with less scope, never with a lower Definition of Done. Put first what the date can't do without.
- Don't make the count a target, compare teams by it, or compare it before and after adding agents. Items can be cut finer without anyone getting more.
- If the owner wants points instead, only Done items earn them. Half an item earns nothing.

### Ask again whether Scrum still fits

Do this at the latest when the Product Goal is reached:

- The work has turned into small fixes and live trouble: look at `cache/agile/kanban.md`, or use its limits inside the Sprint.
- One large change is coming: decide first what it is worth, as in `cache/agile/shape_up.md`.
- The owner can no longer come to refinement and review: Scrum has lost its core. Take the plain list with a lighter look.

## What changes for the other roles

Name `scrum` and the plan ticket on every design ticket. The first opens the other roles' version of this skill.

- **Owner:** Orders the Product Backlog, answers at the fixed times, and looks at the result every Sprint. Doesn't set the number of items, and doesn't hand work to a developer directly.
- **Architect:** Settles early only what is costly to change, and writes down the reason. There is no design phase up front. The Developers decide how to build, so the check of a plan is a talk between equals. If items wait in line for it, it has become a gate.
- **Developer:** Knows the Sprint Goal. "Done" means every line of the Definition of Done. Asks to cut scope, never quality.
- **Design engineer:** True docs are part of "Done", inside the Sprint. An item whose docs are still wrong when the Sprint ends goes back to the Product Backlog.
- **When the design has to change:** if users will notice, the owner decides whether and when. If only the inside changes, the architect and the developers decide. Record it either way.

## Watch for

| What you see | What to do first |
| --- | --- |
| Every event happens, and nothing changes: the same order, the same complaints | Ask of each event which decision it changed. Bring real users to the review |
| Others change the order, or hand work to developers | Make clear who decides. It has to be one person, with the authority |
| The Sprint Goal lists tickets, or was written afterward | Start again from "why is this Sprint worth it?" |
| Work waits for testing at the end, a whole Sprint goes to fixing, or unfinished work is shown "as a preview" | Put testing into the Definition of Done. Select less until every item meets it |
| Design in the first days, building in the middle, testing on the last | Make the items smaller. Finish one together before you start the next |
| Developers report to you, and wait for tasks | Step back. The daily look and the plan are theirs |
| The count of items rises, and users notice nothing | Report results. Keep the count inside the team |
| An item has been "in the Sprint" for three Sprints | Put it back. Order it and size it again |
| New items appear in the Sprint without the owner | Send every request to the owner. Show at the review what it displaced |
| Months of design come before the first Sprint, or a long test phase after the last | Release something small to a few users now |
| "We do Scrum, but without ..." | Put the part back, or call it something else. The missing part is usually the one that would show an uncomfortable problem |
| Drafts pile up for review, or generated code gets an easier bar | Count only Done items, and plan the review time. The bar is the same for all work |

When several of these show up together, fix the owner's authority first, because the rest depends on one person ordering the work. Then fix the Definition of Done, because it decides what counts as progress.

## Done when

At the end of each Sprint:

- Every agent could name the Sprint Goal, and it was an outcome.
- Something usable was finished, and it met every line of the Definition of Done.
- Everything unfinished is back in the Product Backlog, and the owner has given it a place.
- Users used the product, and you can say what that changed in the order. If nothing changed, you can say why.
- The last change to the way of working was checked, and the next one has a check.
- The forecast is a range, and it was updated after this Sprint.

## Then open

- `cache/agile/kanban.md`: urgent work keeps displacing the goal, or you want to limit started work inside a Sprint.
- `cache/agile/shape_up.md`: items keep growing. Ask what they are worth before you refine them.
- `cache/agile/xp.md`: the team needs engineering practices. Scrum has none of its own.
- `cache/agile/which_one_fits_small_team_delivery.md`: you doubt that Scrum is the right choice.
- `cache/agile/which_one_fits_one_person_and_several_agents.md`: the owner is the only person.
- `cache/phased/hybrid.md`: there are approval gates, or the whole design comes first.
- `cache/teams/which_one_fits_coordinating_teams.md`: several teams build one product. They share one Product Goal, one Product Backlog, one Product Owner and one Definition of Done.
- `subjects/cut_and_order_the_work.md` and `subjects/forecasts_and_promises.md`: the items or the dates need more care.
