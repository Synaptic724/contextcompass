# Shape Up: planning version

Purpose
- Helps you run work as bets: a limit set by what the problem is worth, one shaped piece inside it, and a stop at the limit by default.

Use it when
- A problem is worth solving up to a limit, and a smaller version would still do the job.
- Projects keep growing, because every decision uncovers another one.
- Small changes all get finished, and people still can't do the whole job.
- The `dev_cycle` setting names Shape Up.

## Don't use it when

- **Nobody knows what people need,** not even for a small group. Find that out first, with one question and a time limit.
- **Work arrives all the time,** wants a quick answer, or keeps breaking the plan. Pull work from an ordered list instead.
- **Content, approvals and date are all fixed,** and the team has little say in them. An agreed baseline with explicit change decisions fits better. A bet can still pay for an investigation or a build inside that plan.
- **Several services have to change together,** and they release at different times. Settle the interfaces and the release order first. Bet only on the part that one team controls.
- **Nothing can be cut.** A limit only helps when a smaller version still does the job.
- **The plain way is enough.** Use one ordered list, one change at a time, a clear finish condition and a short regular look. That works when each piece is useful on its own and gets checked quickly. Known routine work needs no shaping.
- When the setting is `locked` on Shape Up and one of these is true, say so once, with the reason. The owner decides. Until then, run it.

## Ask first

| Ask the owner | What the answer gives you |
| --- | --- |
| When did this last go wrong? Which step failed, and what did people do instead? | The baseline: how it's done today. Every cut gets compared with it. Without a recent case, watch the work once before you pay for a build |
| What is solving it worth, at most? | The appetite. Ask before anybody talks about a solution |
| What will people be able to do at the end? Or is an answer enough? | The result, and its kind (see the next table) |
| What happens if we leave it for now? What has to wait if we don't? | Whether it beats the other work |
| Who decides, checks and releases, and is their time really free? | Whether the bet can be kept |
| Do you want the full calendar, or only the principles? | How you run it. The full version has six weeks of building, two weeks of cool-down (time for small fixes and the next choice), and a betting table (a meeting that chooses the bets). The light version sets an appetite for each bet, and decides one bet at a time. It's enough for one small team |

- Look at `required_before_code` as well. `part` fits best, because shaping is the design for one bet. Two values clash. With `whole`, everything is designed before the first bet, and the next choice is no longer open. With `none`, code can start on something that nobody has shaped. Say which two settings clash, and ask the owner.
- Agree on the kind of result before the bet. Nobody changes it afterward.

| The work | What the bet buys |
| --- | --- |
| A change to something that people already use | A useful version that people can use, inside the limit |
| A new product whose core is unproven (R&D mode) | An answer about the core. "This can't work" counts as an answer |
| A new product whose structure holds (production mode) | A part that works in the joined product, even before the launch |
| The last stretch before a launch (cleanup mode) | Only what would stop the launch, picked day by day. Keep this phase short |

## The rules that make it what it is

1. **Set the appetite before the solution.** The appetite is the most that the problem is worth. An estimate says how long one solution would take. An appetite that comes first changes the design. A limit that comes after the design is only a deadline.
2. **An appetite is time and people together.** "Two weeks" says little when the only person who can check the work has an hour.
3. **Time is fixed, and scope moves.** Scope is what the work includes. When even the smallest useful version doesn't fit, narrow the problem, pay for a small investigation, try another way, or say no.
4. **Shape it before anybody bets.** Shaped work is rough (the details are open), solved (the main route works) and bounded (it's clear where it ends). Whatever could take several times the limit gets settled before the bet.
5. **The owner bets.** A pitch is an offer in writing. Reading it or liking it funds nothing. A bet names a result, and reserves workers and time for it. It covers this round only, so that the next choice stays open.
6. **Protect the bet.** Its developer gets no other work until it ends. Time that stands in two plans protects neither. Only a real incident goes first.
7. **Hand over the bet, not tasks.** The developer finds the tasks, because the real ones only show up while building.
8. **Get one thin piece working end to end first.** Layers that are built apart can all look finished while nothing works together.
9. **Cut scope, never a safeguard.** The rules that keep people and data safe hold for the smallest version too, from the day it exists.
10. **The work stops at the limit by default.** More time is a new decision, weighed against the other work. This makes people cut early, and leaves the next round open for something better.
11. **Keep no queue of old ideas.** An idea comes back when somebody makes a fresh case for it. What the team already owes isn't an idea: incidents, known risks, promised dates, promised fixes, and the worries of people who find it hard to ask twice. Track those, each with an owner and a date.

- What may change: the length of a round, the meetings, the titles and the charts.
- What may not: a problem, an appetite and a rough solution in writing, a real decision about capacity, a developer who may find tasks and cut scope, and a default end.

## How to run it with this team

What stands in for habits that were made for people

| Habit | Here |
| --- | --- |
| A six-week cycle for everybody | An appetite for each bet, and one decision at a time. Several small pieces can share one limit, and the developer orders them so that all of them get finished. A shared calendar helps when many teams need the same rhythm |
| Two weeks of cool-down | The gap between two bets, for small fixes and the owner's next choice. The architect can shape the next idea while this bet is still being built. The gap isn't extra time for unfinished work |
| The betting table | The owner, with a few pitches side by side. You bring the capacity, the architect brings the shape, and a developer says whether it can be built |
| A protected team | One developer on one design ticket, until the bet ends |
| The kick-off meeting | The developer reads the pitch and the code that it touches, and asks before planning |
| Talking about progress | Everything is on the ticket: the last result, the open question, and which version was checked. Workers lose their memory, and the next one has to go on from there |
| An appetite in team weeks | Count what is scarce: the owner's decisions, human checks, rework, joining the pieces, and a release window. Agents draft quickly, but that gives you no number to shrink the weeks by |

Plan: from an idea to a bet

1. Take the problem, not the feature. "Add an app" can mean anything. Ask for the last real case. Split a request that holds several problems.
2. Get the appetite from the owner. Show two or three sizes, and start with "build nothing, and watch the work once". Say what each one buys, and what it leaves open.
3. Let the architect shape it with the owner. Then check the five parts of the pitch:
   - **Problem:** a real case, and how people manage today. Without it, nobody can judge what the pitch is worth.
   - **Appetite:** how long, and whose time.
   - **Solution:** the main route. A few words leave the developer guessing. Finished screens close choices before anybody knows their price. Somebody who does the job and somebody who knows the code have both walked through it.
   - **Rabbit holes,** risks that could use up the whole limit: each one is tested, avoided, or a reason to drop the pitch.
   - **No-gos:** what people might expect, and won't get.
4. Look at the test behind each rabbit hole. A good one has its own small limit, and says beforehand which result would change the pitch. A pass in a supplier's test system can still fail in our setup. When that is all you have, write it down as not proved yet, and make it the first question of the build. Leave the details to the build too. Finishing every screen before the bet spends the build time in advance.
5. Check that the time is real, for the developer, the checker, any specialist, the owner and the release window. Name who handles incidents meanwhile. When two pitches need the same person, choose one, or ask for an honest smaller version.
6. Put a few pitches side by side for the owner, with "do nothing" among them. Show for each one the result, what it takes, what could defeat it, what nobody has proved yet, and what has to wait. Ask of each one: does the problem matter now, is the limit right, does the solution hold, and are the right people free? Recommend one. The owner bets, says no, or sends it back to be shaped.
7. Write the bet down, like this:

| Part | Example: change the delivery day of a parcel |
| --- | --- |
| Problem | People who won't be home call the help desk. The desk changes the day, and then phones the depot. Last week, three parcels went out anyway |
| Result | People change the day online or by phone, and the parcel doesn't go out on the old day |
| Limit | One week, one developer, and four hours of the owner's time. One of those hours is kept back for surprises. Thursday's release is the last one |
| Must hold | Only the receiver can change the day. The same check decides online and by phone |
| Rabbit hole | A change after the depot has closed its list. Settled: refuse it, and say what to do instead |
| Not proved yet | Whether a parcel really leaves the depot's old list in our setup. It did in the depot's test system. This is the first question of the build |
| No-gos | Choosing an hour, changing the address, leaving it with a neighbor |
| Has to wait | The new label printer |
| At the limit | It stops on Friday if the result isn't there. The help desk goes on as before |

Get ready: the bet becomes one design ticket

1. Make one ticket for the whole bet. Don't cut it into tasks or layers.
2. Put the pitch and the written bet on it. Add who may decide what while it runs.
3. Ask whether the bet changes a promise in the design. A new layout fits inside the old promise. A changed rule that other parts rely on doesn't. When a bet changes a promise in the design, the design changes before the code, and the owner agrees.
4. Reserve the checks now, with time for rework and for one interruption. Start only as much as that time can check.
5. If a rule asks for a second qualified person, reserve that person. A review by another agent helps, and doesn't replace them.
6. If somebody outside has to approve it, write down when, and which proof they need. Producing that proof is part of the bet.
7. Ask the developer for a plan that names the hardest open question, the first thin piece, and how each gets proved. A thin piece can be one made-up parcel that gets a new day online and leaves the old list. Don't ask for a full task list.

Look: while the bet runs

- Read it by scope, not by finished tasks. Here, a scope is a part of the bet that can be finished and checked on its own. A task list can't show the work that nobody has found yet.
- Expect the scopes after the first piece works, not before. Each one says what must work when it's finished.
- Keep the hill chart on the ticket. It says where each scope stands, and what shows it:

| Position | It means | Example |
| --- | --- | --- |
| Uphill | Still finding out how | "Take the parcel off the old list": it worked in the depot's test system, and nobody has seen it in our setup |
| At the crest | The way and the remaining work are clear | The same scope, after one test parcel left the list in our setup |
| Downhill | Doing known work | "Change the day": it works online. The help desk's screen is left |
| Finished | Its check passed | "Refuse a late change": refused online and by phone |

- Only proof moves a scope: a thin piece that works, a behavior that somebody saw, or a question that got settled. A hope, a date or a planned test moves nothing.
- Look at what a waiting scope waits for. If the test repeats something known, the scope is downhill. If the test shows whether it works at all, the scope is uphill.
- A scope that moves back is useful news. Ask what was learned.
- A scope that doesn't move is stuck on a question. Ask which one. If it holds two problems, split it. If two scopes can only finish together, join them.
- A small step can hide most of the work, such as taking something back at a partner. Ask first whether that step can be simpler. If not, make it a scope of its own, as long as it can be finished and checked alone.
- Get the hardest question answered early, while the answer can still change something.
- A position isn't a forecast. For a date, add up the known work, what it waits for, the checks and a real release window.
- "All tests passed" is a claim to check. Look at the joined version, the failures that it should survive, and what will really be released.
- When checking one draft takes longer than planned, start no new ones. Settle the essential behavior first.

Replan: when it doesn't fit

- **Cut before you ask for time.** Ask for each open piece: who would miss it, compared with today? What happens without it, how often, and how bad is that?
- **Sort the pieces.** A must-have is something that the scope can't be complete or safe without. A nice-to-have can stay out, and gets a "~" in front of it.
- **Count what a cut really gives back.** Take the work that was left, and subtract removing it and checking again. A cut that saves six hours and takes two to clean up gives back four. It only helps when somebody can use those hours.
- **Ask who pays for the cut.** A manual step is fine when the staff can carry it, people can still do the job and the safeguards hold. When the cut sends everybody back to the old workaround, the result is gone.
- **A real incident goes first.** Then plan the bet again with the time that is left: cut, stop, or bring it back in another form. Tell the owner openly.
- **Any other new request waits for the next bet.**
- **When the work shows that the design doesn't fit,** the developer brings proof, and the architect answers. The design changes before the code.
- **When a finding rules the result out,** and no smaller version is worth having, stop now. Don't wait for the limit.

Close: with the result, or at the limit

When the result is there
1. Check the hard cases on the joined version, before the last release window: two people at once, somebody who changes their mind, a partner that doesn't answer. Late checks get squeezed.
2. Hold the release when an open question makes it unsafe, even if everything else is finished. Write down who can lift the hold, and on what proof.
3. Keep four facts apart: tested, deployed, available and used. A change to something in use is done when the people it's for can use it. Instructions that they need for safe use belong in the bet. An announcement can wait.
4. Don't claim more than you saw. "Used" doesn't mean "helped".
5. List the nice-to-haves that stayed out. What was cut on purpose isn't a gap.
6. Treat new wishes after the release like any other idea. They need shaping and a bet.

When it isn't
1. Stop the work. Write down what is finished, and what stood in the way.
2. Leave the running system whole. The new path stays off, and the old way still works.
3. Keep the work and its proof, with the unfinished parts marked.
4. Keep every duty to people. If some already use it, let nobody new in, sort out each open case, and make sure that they have another way. Then switch it off. The owner agrees to this first. Ending the bet doesn't end an incident.
5. The architect says which design applies now. The design engineer compares the code with it.
6. Free the developer for the next bet.

More time is possible only when everything left is a must-have and no question is open
- Must-have means after every cut that you can find. No open question means that every scope is downhill.
- A free release window next week doesn't answer an open question.
- The owner still decides. Show the new limit, what has to wait for it, and what success still means. Time that was already spent isn't a reason.

After a stop, it comes back only as a new pitch
- Say what changed, which old work is still good, what is left with checks and release, and the new appetite. The owner can still choose something else.

After a few bets: keep, change or drop the method

- Repair first what failed. When one person was needed in three bets, run fewer bets. When a question stayed open because nobody asked the staff, ask them while shaping.
- Keep it when useful results reach people, and the daily work doesn't suffer.
- Keep only small shaped bets, without a calendar, when large projects are rare.
- Recommend another way when daily work keeps breaking the bets, checks pile up, and small fixes wait too long. The owner decides. Say when the change starts, and where the running bet goes.
- Count honestly. Start on the day that the idea came up. Include the shaping, the bets that were refused or stopped, and the work that moved to other people.

Beside other ways of working

- Small fixes and incidents can run from a list with a limit next to the bet, as long as they don't use up its time. A large repair competes as a bet.
- Releases keep their own rhythm. A checked fix doesn't wait for the end of a bet.
- In Scrum, shape before you refine the Product Backlog, and use an appetite to cap large work. Don't call a six-week cycle a Sprint, which lasts a month at most. Don't keep a separate queue of bets beside the Product Backlog.

## What changes for the other roles

Name `shape_up` on the ticket for the shaping and on the ticket for the bet. That opens the other roles' version of this skill.

| Role | What changes |
| --- | --- |
| Owner | Sets the appetite, bets, answers short questions while the bet runs, and decides about any extra time |
| Architect | Leads the shaping with the owner: problem, appetite, rough solution, rabbit holes, no-gos. Settles what is expensive to reverse, and leaves the rest to the developer. Once the owner bets, writes what the pitch promises into the design entry. Checks the plan for the hardest question and the first thin piece, not for a full task list. Answers questions while the bet runs |
| Developer | Finds its own tasks. Gets one thin piece working end to end first. Says where each scope stands, with proof, and proposes cuts |
| Design engineer | Writes the docs patch from what the bet promises, with the no-gos and the cuts. What was cut on purpose isn't a gap. A missing safeguard is |

## Watch for

| What you see | What it is | What to do |
| --- | --- | --- |
| The plan promises a fixed set of screens | A wish with a deadline | Send it back to shaping. Ask how it's done today, and for a smaller result |
| Design, code and tests are all green, and nobody has tried one whole case | Work cut by layer | Try one real case end to end |
| Every scope moves a little each week, and all of them are downhill | Positions without proof | Ask for the last question that each one answered. Move it back when the way isn't clear |
| Unfinished work slides quietly past the limit | The limit has stopped working | Compare the end, the open must-haves and the next bet. Stop it, or let the owner decide |
| "We're almost there" is the reason for more time | Time already spent, used as an argument | Check the two conditions for more time |
| An unfinished launch is now called an investigation | The question changed after the answer | Judge it by the result that was written down |
| The developer keeps getting pulled away | Protection on paper only | Cover the daily work, promise less, or recommend another way of working |
| A promised fix disappeared after a "no" | A duty treated like an idea | Put it back, with an owner and a date |
| It shipped, and the staff do the missing part by hand | The cut moved the work | Count their time, and compare it with the old way |
| The new route has its own copy of an old rule | The limit pushed somebody to copy it | Send both routes through one check before it ships |
| Drafts wait for the one person who can check them | More was started than can be checked | Go back to one active piece until the checks catch up |

## Done when

- The owner agreed to the pitch, the appetite, the result and the limit before the work started.
- The bet ended on purpose: the result is there, it was stopped, or the owner set a new limit.
- Nothing unfinished runs on quietly.
- The safeguards were checked in the version that went out.
- The cuts and the no-gos are written down.
- Everything that the team still owes has an owner and a date.
- The design and the context docs say what is true now.

## Then open

- `cache/agile/which_one_fits_small_team_delivery.md`: the choice between Scrum, Kanban and Shape Up is open again.
- `cache/agile/which_one_fits_one_person_and_several_agents.md`: one person has to check the work of several agents.
- `cache/agile/kanban.md`: independent small work arrives all the time.
- `cache/risk_first/lean_discovery.md`: nobody knows yet whether the problem or the idea is worth a bet.
- `cache/phased/which_one_fits_regulated_or_fixed_scope_delivery.md`: the content, the date or an approval is fixed.
- `cache/teams/which_one_fits_coordinating_teams.md`: the result needs several teams.
- `subjects/forecasts_and_promises.md`: somebody needs a date from you.
