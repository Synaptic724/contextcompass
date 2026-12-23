# Which one fits: Who keeps the project moving?

Purpose
- Choose who follows each promise until the receiver can act on it: the ones doing the work, a duty that rotates, or a project manager.

Use it when
- A dependency has no owner: every part is finished, and nobody takes the result to the one who needs it next.
- The owner asks whether the project needs a coordinator, or whether it still needs the one it has.
- The same handoff failed more than once, or two records give different dates for the same result.
- Promises to a supplier, another site or another team now move together, so that one new date upsets the others.
- The project is ending, and somebody has to take over what is still open.

The options
- **Direct coordination, the plain way.** Whoever finishes a result takes it to the one who needs it next. The team settles routine dependencies among itself.
- **A rotating duty.** One of the team watches the dependencies for an agreed period, then hands the open promises to the next one.
- **A project manager.** One person stays responsible for the whole plan, the dependencies, the forecast, the contact with people outside, and the decisions that have to go higher, within written limits.

Ask first

The owner and the team decide this together. Start with question 1, because it can show that no coordinator is missing at all. Take three recent delays to answer it. Where did each one wait, who could have acted, and would another arrangement have changed it in time? Three cases show how it happens, and not how often.

1. **Which handoff failed last, and what did the receiver lack?**
   - A decision: get the decision.
   - Someone to receive the result: name them.
   - Access or a test environment: get that. Asking the sender more often changes nothing.
   - A free reviewer: that is a queue. Look at how much comes in and how much can be checked.
   - Nothing was lacking, and still nobody followed up: that is what a duty or a project manager is for.
2. **Can the people involved talk to each other and act on what they agree?**
   - Yes: start with direct coordination.
   - No, because the promises cross organizations: they may need one lasting contact who answers for them. That points to a project manager.
3. **How does the work hang together?**
   - Separate pieces that are joined at the end: direct coordination. If they all need the same reviewer, show the queue and the order. Someone who carries messages between every two of them can make it slower.
   - A chain, where each one needs the result before it: for every handoff, name the result, what the receiver can do with it, and the latest useful time.
   - A loop, where each answer changes the other's work: put the ones who have the evidence in direct contact. Name one person who works out what the change does to promises made to others.
4. **Who sees the whole when one date changes?**
   - Someone already updates every affected decision, and does it reliably: keep that. A second report buys little.
   - Several records give dates that can't all be true: say which record counts, and give one person the job of bringing the others in line.
5. **How often does it come back, and what does a missed turn cost?**
   - Now and then, and a miss can be repaired: a rotating duty.
   - Tight supplier windows, or dependencies that last a long time: one person who stays.
6. **Could a substitute go on after a break?**
   - Yes, because the record shows the last confirmed result and the open decision: a rotating duty can work.
   - No: repair the record and name a deputy first. Do this even if you also need a permanent project manager.
7. **What may the coordinator decide, and what stays with others?**
   - You can write down both: do it before the first escalation. Someone can be free to reorder agreed work and still not be allowed to spend more, change what was promised about privacy, or switch something on for users.
   - Nobody can write it down: don't appoint anyone yet. A manager who can't get at the promises, the forecasts and the people who decide leaves the work undone.

Where each one works best

**Direct coordination**
- Best with few handoffs, one owner who can be reached, and quick feedback. Problems get solved where they come up.
- Not when everyone can finish their own part and nobody answers for the joined result. Not when the next one works at another time and never sees the result.
- Look for this: every receiver can name the result they wait for, who owes it, and what blocks it.

**A rotating duty**
- Best when follow-up comes now and then, is much the same each time, and several of the team understand it. It spreads what they know.
- Not when every turn has to rediscover the exceptions, or restarts the talks with a supplier. Then the rotation is too thin.
- The duty changes hands. The authority to decide doesn't. Scrum and Kanban don't define this role, so write down what it covers. Give people outside one contact who stays the same.
- Look for this: a substitute can find the next promised action in the work record alone.

**A project manager**
- Best when many linked promises live on across releases, suppliers or teams, and the owner needs one forecast for all of them.
- Not when the thing that is missing is an environment, access or a decision. No report supplies a test environment. Not when two peers could settle it between them.
- It doesn't have to be someone new. One of the team can do it with protected time. If that time goes into urgent repairs, the plan has lost its manager.
- Look for this: smaller remedies were tried, and handoffs still get missed or promises still clash. The mandate is written down, and so is what ends it.

One example, three answers. A shop lets customers reserve online and collect in the store.
- **Direct.** Two developers build and test it in the same hours. How long a reservation holds is a question for the owner. A project manager between the two would add a wait, and couldn't answer that question either.
- **Rotating.** Now the supplier of the store's tills answers at night. Each day one of the team looks for open answers. The record names the original request, the last known result, who waits for it, what isn't safe to do yet, and the next question to ask. So nobody sends the same order twice.
- **Project manager.** Now the supplier needs a test day, the store has to arrange a rehearsal, and a second store wants a start date. Each date can undo the others. Someone has to ask what a new date displaces, and bring the owner a choice while there still is one.

This is what a useful message from that project manager looks like. It says what is confirmed, what depends on it, the choice, the date for the choice, and what is still open:

> The supplier can show the reservation on Thursday. The store can rehearse on Friday, but only if Thursday works. Staff are confirmed for the first store only. Please decide by Wednesday: start with the first store alone, or move the rehearsal. Still open: the supplier's test, and the store's yes.

If the same facts already reach the right people another way, don't add a coordinator.

What each one costs

| | Direct coordination | A rotating duty | A project manager |
| --- | --- | --- | --- |
| **Effort** | Low while people can reach each other. Interruptions cost time when one scarce expert has to answer | Every turn spends time on finding out where things stand. One contact can cover several similar follow-ups | Protected time that displaces other work. It also takes time from the specialists who are already short of it |
| **Time to a useful decision** | The shortest way when the owner is there. Weak when the work spans shifts | A late answer gets picked up at once, if the next one has access. Talks may start over for nothing | Clashing dates show up early, while there are still options. A fix that has to pass through the manager comes later |
| **Testing and reliability** | Builder and tester can reproduce a failure at once. A shift that wasn't there may never see the result | A handoff that names the tested version and the open state makes recovery repeatable. An incomplete one can trigger the same remedy twice | Can reserve a shared environment and see to it that the joined checks happen. Only the run itself shows the behavior |
| **What goes wrong first** | Nobody answers for the whole | The context gets lost between turns | The manager becomes the only one who knows, and decisions wait |

What combines, and what clashes

Goes together
- Direct contact between the ones who do the work, and one named owner for what a change does to everyone else.
- A project manager who watches the supplier's promise, while the developers choose their own plan and the one who runs the service decides whether to accept it.
- A rotating duty that covers the project manager's absence.
- Any way of leading, with any of the three:
  - Give a plain instruction when a decision has been made by someone who may make it, and several workers are about to act against each other. The authority comes from the decision, not from the tone.
  - When two sides disagree, put both readings next to the same example. Take the open question to whoever may decide it. Talking it through doesn't give you the right to choose for the owner.
  - When you hand work over, agree on the result, the limits, the evidence, and where an exception goes. Without a limit and a receiver, handing over turns into abandoning.

Clashes
- A central approval for every task, in a team that is allowed to decide for itself.
- "We decide that ourselves" as the answer to a real limit. What goes beyond the given authority goes to the one who has it.
- Two authorities that promise different dates. Reconcile them, even if each record looks complete.
- A coordinator who settles a design dispute. It belongs to the ones who can check the design and the evidence. The coordinator keeps the open question visible.
- A coordinator who takes over the roles of a required method. In Scrum the developers decide who does what, the Product Owner answers for the value and the order of the work, and the Scrum Master doesn't assign tasks. Keep the accountabilities of any method that is required.

In a team of AI agents
- The team always has a project manager. So the question is about the people and the teams around the project.
- The role of project manager gives an agent no authority of its own. It has what the owner gave it, and nothing more.
- An agent can chase an item that was paused on purpose, or take a message for an acceptance. Weigh these errors against how follow-up goes today before you hand it to an agent.
- An agent that has lost its memory is a substitute. So question 6 matters even when the project manager never changes.

What would change the answer
- **Try the lighter arrangement first,** on comparable work where a miss can be repaired. Measure the time from "the result is there" to "the receiver can act". Count decisions that are open past their useful date, needless escalations, double updates, and rework because a condition got lost. Count the coordination itself as well.
- **Access keeps failing:** fix the access. A coordinator doesn't.
- **Dependencies keep going without an owner, although everyone has access:** the case for a named project manager gets stronger.
- **Work stops as soon as the coordinator is away:** repair the record and the deputy first.
- **A new design removes the dependency:** ask again whether the role is needed.
- **The joint work ends:** hand over every open promise to a named owner, and stop the reports. If the role simply ends, people don't know who follows up.

Then open
- Direct coordination: `cache/teams/cross_team_coordination.md` to find, test and remove a dependency between teams (project manager). `cache/agile/scrum.md` when the team runs Scrum and its roles have to stay intact.
- A rotating duty: `cache/agile/kanban.md` to see what waits, how old it is, and what may be pulled next.
- A project manager: `cache/managing/project_management.md` for the whole discipline (project manager). `cache/managing/pm2.md` or `cache/managing/prince2.md` when one of these methods is required (project manager).
- `cache/managing/which_one_fits_project_governance.md` when the open question is who may approve money, stages and changes.
- `cache/managing/which_one_fits_project_forecast.md` when a promised date is already slipping.
- `cache/teams/which_one_fits_coordinating_teams.md` when several teams have to deliver one result together.
