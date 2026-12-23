# Cross-team coordination: planning version

Purpose
- Get a change that crosses teams tested as a whole and delivered in time, with as little standing coordination as possible.

Use it when
- A piece of work needs something that another team, a supplier or a decision maker controls.
- Every part is reported done, and the combined result fails or still waits.
- The owner or a contract names Nexus, LeSS or a SAFe train.
- A shared event or plan may have outlived the problem that it was for.

## Don't use it when

- **One team can finish the whole change.** Several components and a long queue do not make several teams. One ordered list and a joined test are enough. A joined test is a run of the real parts together.
- **The "teams" are agents that work for one owner.** They are one team. What limits them is the time to check and combine their work. Use the crossing record below where two tickets meet, and leave the rest.
- **The teams have nothing to deliver together.** One report about unrelated products is no reason to plan together.
- **One contract does not match.** That calls for one joined test, and no framework.
- **Nobody has tried direct contact and a joined test yet.** Try both on the next change before you offer a framework, unless the owner or a contract has fixed one. For that, the rules under "Every crossing" are enough.

## Ask first

Start with one recent change that needed more than one team and went wrong.

| Ask | What the answer tells you |
| --- | --- |
| When did the team that needed something first see how the other side really behaves? | Late: bring the first joined test forward. Early, and nobody could act: look for missing access or authority. A meeting does not supply those |
| Who can change the thing that we wait for? | That party is the provider. The owner of a ticket may have no say in a supplier's schedule |
| Would another owner or another interface remove the wait? | Yes: measure every other arrangement against that simpler one |
| Which parts can be released alone? Which promises break while old and new versions run side by side? | What breaks needs a shared plan. The rest goes on alone |
| Which teams can talk to users, and change every layer of a feature? | Hardly any: the wait comes from how the teams are cut. Shared events will only show it. Most of them: look at how early their work is tested together |
| Who holds the agreement with the supplier? Who can free time on both sides for a real test? | Put both names on the ticket |
| Which approval is really needed before people get the change? | Keep that one at the release. It does not hold back the joined test |
| Has the owner or a contract fixed a framework? Does `dev_cycle` in the config allow Scrum? | Fixed: run it, and say once, with the reason, if it fits badly. Not fixed: offer what fits, with direct coordination beside it. `dev_cycle` has no name for Nexus, LeSS or SAFe. Nexus and LeSS build on Scrum, so offer them only when it allows Scrum |

## The rules that make it what it is

### Every crossing

A crossing is a place where a result needs something that another party controls. The party that needs it is the consumer. The party that can supply it is the provider: a team, a person, a part of the software or a supplier. These rules hold in every arrangement. Without a framework they are the whole method: direct dependency management.

1. **Write a dependency as a condition, never as a bare link between two tickets.** Say which result needs it, what has to be true, and who can make it true. A link is only a guess. A condition can be shown to be wrong.
2. **Keep the wait on the work that needs it.** Take the prerequisite away in thought. If the result still works within its real limits, that work does not depend on it. Drafting a text message does not need the supplier's test account. Seeing the message arrive does.
3. **Remove a crossing before you manage it.** There are four ways:
   - Give one team the whole slice, when it has the skills and can get the decisions.
   - Put a shared rule in one place, and let the others call it. A second place that writes the same data brings the risk back.
   - Make the boundary stable and testable. The new reader is ready before the new writer is switched on. Old messages still have to be handled.
   - Make a scarce thing available on demand, such as a test environment. Outages and supplier changes still need a named contact.
4. **Keep five facts apart: asked, acknowledged, tested together, given to users, seen to work for them.** Each one needs its own proof. A part that passes its own tests proves only that part.
5. **A stand-in keeps work moving, and never closes a crossing.** The real counterpart can differ in timing, in retries and in the fields that it accepts. Keep a mismatch that you found, and run it again on the corrected version. Kinder test data hides whether the repair works.
6. **A result belongs to the exact combination that ran.** That means the builds, the old input that was still waiting, the settings and the environment. When one of them changes, repeat the tests that it can affect.
7. **Agree on the meaning, and not only on the fields.** Use one concrete example, with both sides present. Cover missing, old and repeated input, and what a silent counterpart means. Two teams can share a field and understand it differently.
8. **A role in an event gives no authority.** Find out who can really release, commit the supplier or accept a cost. Whoever runs the event brings those people together, and cannot decide for them.

When the owner names a framework, keep its whole set of rules. When you borrow one practice, call it by the practice's own name.

### Nexus

For about three to nine Scrum Teams that already work well, on one product, when the trouble is to see and fix integration in time.

- One Product Owner and one Product Backlog. Everything else in Scrum stays.
- **The Nexus Integration Team is accountable for a Done, usable Integrated Increment at least once every Sprint.** That is the combined product, up to the shared quality bar. Its members are the Product Owner, a Scrum Master, and people with the skills that today's integration problems need, so they can change. For a member who also works in a Scrum Team, this work comes first.
- **The Scrum Teams do the integration work themselves.** The Nexus Integration Team coaches them and helps to remove what blocks them. When it merges and tests for everybody, it has become one more queue.
- There are three artifacts, each with a commitment: the Product Backlog with the Product Goal, the Nexus Sprint Backlog with the Nexus Sprint Goal, and the Integrated Increment with the Definition of Done. All the teams define and keep that one Definition of Done. A team can be stricter with its own work.
- The Nexus Sprint Backlog shows what the teams need from each other. A list of milestones without a consumer, a shared behavior or a version hides it.
- The Nexus Sprint Goal is one outcome. When it is only a sum of unrelated tasks, ask why these teams are in one Nexus.
- Cross-Team Refinement goes on all the time, and makes dependencies smaller. Nexus Sprint Planning sets the goal and lines up the team plans. The Nexus Daily Scrum inspects the combined work, and the teams' Daily Scrums use what it found. One Nexus Sprint Review replaces all the team reviews. It is no release gate: a Done Increment can go out before it. The Nexus Sprint Retrospective ends the Sprint.
- Work that misses the Definition of Done goes back to the Product Backlog. Without any new Done Integrated Increment, the Nexus missed its commitment for that Sprint. That is no reason to cancel. Only the Product Owner can cancel, and only when the Sprint Goal is obsolete.
- Free to choose: test tools, environments, records, and who approves production.

### LeSS

For two to eight teams on one product, when ordinary changes queue at a team for each layer. It changes the teams themselves.

- One Product Owner, one Product Backlog, one Definition of Done, and one Sprint that all the teams start and finish together. The product is drawn broadly, around what its users really use.
- **The teams are lasting feature teams.** Each has what a whole feature needs: the skills, access to all the code, a way to test, and direct contact with users. Without that, a common Sprint only gives the old waits a shared calendar.
- The product group takes on the whole structure at the start. The organization around it changes step by step.
- Refinement is best done by several teams together. Sprint Planning One is common: the teams pick items, clear up questions, and find where they need each other. Sprint Planning Two is about how, usually for each team. Teams with closely related work do it together.
- **The teams coordinate directly.** They talk, they show it in code, and they use component mentors: people who know a part and help others work on it.
- A full-time Scrum Master serves one to three teams. Managers are optional, and work on how the organization delivers.
- One Sprint Review looks at the whole product. Each team holds its own retrospective. Then the Overall Retrospective takes what hurts all the teams, and picks an improvement to try.
- **LeSS Huge** is for eight teams or more, when one Product Owner can no longer order the product well. First simplify the backlog, and let the teams clear up more with users. If that is not enough, add Requirement Areas step by step. An area is a lasting group of customer needs, with four to eight teams and an Area Product Owner. Every item belongs to exactly one area. There is still one backlog, one overall order, one Sprint and one Definition of Done. An area named after a database or an interface brings the handoffs back. With fewer teams, narrow the group's work or broaden the teams' skills before you pay for more roles.

### SAFe at train level

For several teams in one lasting value stream, when their objectives keep competing for the same teams, suppliers or rollout windows.

- An Agile Release Train is a long-lived group of Agile Teams, often 50 to 125 people, that can build, check and deliver its solutions.
- Product Management orders the train's backlog. Product Owners keep each team's backlog in line. The Release Train Engineer runs the events and helps to remove what blocks the teams. The System Architect looks after interfaces and quality requirements. Business Owners answer for return, governance and compliance. The teams build, and they own the joined tests.
- A Planning Interval covers several short iterations. PI Planning, typically two days every eight to twelve weeks, gives two things. The PI Objectives are the outcomes that the teams commit to. The ART planning board shows forecast dates and dependencies.
- **A date on the board is a forecast.** Only the supplier can commit the supplier.
- The System Demo shows the combined work every iteration, in an environment like production. When a part is simulated, say so in the demo, and keep that crossing open.
- The Innovation and Planning Iteration keeps time for learning and for the next plan. Inspect and Adapt ends the interval: the whole result, the measurements, and a workshop on what keeps going wrong. The improvement goes into the ART Backlog, and is weighed for the next plan.
- **The end of an interval is not a release date.** Compatible work can go out earlier. Local fixes do not wait for PI Planning.
- Older texts say Program Increment and Program Board for the interval and the board.
- This covers one train. For the levels above it, ask the people who run SAFe for the owner.

## How to run it with this team

### What stands in for people

The owner and the four roles are one team here, however many agents they use. The other teams are groups with work of their own. Suppliers are providers.

| The method counts on | Here |
| --- | --- |
| One Product Owner who orders the work | The owner, or one person that the owner names. You prepare the order, and bring the choice. When two people set the priorities of one product, get that settled first |
| People who talk as soon as something comes up | The two developers write to each other on the design ticket, with the failing example. Don't carry messages between them. When the other side isn't on our tickets, the architect says what is needed, you put it into a few sentences, and the owner passes them on |
| A daily look at the combined work | Your look at the open tickets. Ask what ran together since last time, and on which versions |
| Integration work that comes first | A ticket that repairs the combined result goes before the tickets of a single team |
| What people remember | The ticket. A worker that stops writes what was proposed, what really ran, what is still open and who can do it. The next one checks what already reached the outside before it tries again |
| Scrum Teams made of people | Nothing. Agents are tools of a team, and one person is not a Scrum Team. One owner with agents can borrow the shared goal, the Definition of Done and the joint review. Don't call that Nexus or LeSS |
| Teams in one place, and set lengths for events | Nothing that is known to work. Say so once when the owner has fixed a framework that asks for it |

### Plan

1. Take one change that a user can try from end to end. Follow it from the request to the place where data is written, to the background work, to what the user sees. Then start from a failure or a restart, and go backward.
2. Write down each place where another party controls the answer. Look further than the code that calls other code. Look at shared tables, other readers of a queue, older versions that still run, nightly jobs, test data, settings, and instructions for operators.
3. Try the four ways to remove each crossing. Bring in the architect when a rule or an interface would move.
4. Put the riskiest joined test first, and keep it small. One example that contradicts the agreement is enough to show that it is unclear. Polish comes later.
5. Count the real capacity on both sides: the days of work, and the hours when both sides are there. Access that comes with one day left does not help a test that needs three. Then book the next window at once.
6. Hand out one writing ticket at a time for each shared contract. The workers share one folder, and two writers on one contract are likely to bring more repair than speed. A read-only search can run beside it, when somebody has time to read what it finds.
7. Start only as much as can be checked and combined. The next change to a contract waits until the joined test and the check of this one are done.
8. When old and new versions will run side by side, order the work in steps. First every reader can read the new form. Then the new writer goes on. Taking the old form away is a ticket of its own, and it waits for proof that every reader has moved.

### Get ready

Find out which kind of crossing it is. That decides who can settle it.

| Kind | Example | Who can settle it |
| --- | --- | --- |
| Behavior | What happens when an old message arrives last | The teams on both sides, with the architect for the promise |
| Decision | Whether a customer pays for a redirect | The owner |
| Resource | A supplier's test account, and a slot to use it | The supplier, through the developer who works with it |
| Release state | A new message may go out only when every reader understands it | Whoever releases, after a check of the running versions and the waiting messages |

Put a record on the design ticket for each crossing, in part 1 under "What another team or company has to deliver". It lives longer than that ticket. When the ticket closes and both real parts haven't passed together yet, move the record to the release ticket:

| Field | Example from a parcel service |
| --- | --- |
| Needed for | A customer redirects a parcel, and the driver app shows the new address |
| Condition | The route planner sends a version number with each address. An older version never replaces a newer one, even when it arrives later |
| Provider | The routing team |
| Runs together | Planner 4.2, driver app 3.7, the messages that already wait in the queue, the staging environment |
| Joined test | Redirect a parcel after the route is planned. Deliver the old and the new message in both orders. The app shows the new address each time |
| Slot | Thursday. The routing team has to confirm it by Tuesday |
| Facts so far | Asked: Monday. Acknowledged: no. Tested together: no. Given to users: no. Seen to work: no |
| If it does not come | The screen goes on with a stand-in. Redirect stays switched off. The owner decides about a smaller scope |

The joined test is ready to start when the provider has acknowledged the exact version, environment and time. The release needs one thing more: a person with a name who decides about it. Other work on the ticket can start before the test, and its result is provisional.

Give each worker the outcome, the agreed design, the version of the code, the edge of its work, and the tests that it can really run. Use made-up data, and keep real records and credentials out of the ticket. Ask it to return the exact combination that it tested, what failed, and what is still missing.

### Look

- Take the crossing with the nearest slot or cutoff first. Has the provider acknowledged it, or does only our plan say so?
- For every "tested": on which versions? Did the contract or the shared code change since then?
- What do several tickets wait for? Many changes blocked on one specialist call for training and a safer interface. Teams that need weeks to agree on one priority call for one common order.
- When two reports disagree, see whether both looked at the same version. Read the failed test first.
- When a problem comes up again and nobody repairs it, look for missing responsibility, time or access.
- When both sides already talk and still cannot act, see whether they read the same signal differently. If they do, settle what it means. One more channel does not help.
- When the drafts go up and the number of accepted changes stays the same, there is one writer too many. Give the second worker something to read or to check.

### Replan

When a date, a counterpart or a result changes:

1. Write down the new fact, and which result it hits. Leave the original objective where everybody can read it.
2. Let unaffected work go on. Keep the affected part closed to users.
3. Work out the next slot from the real capacity on both sides. Move optional work to protect it.
4. When the objective cannot be met, bring the owner the choice between a smaller scope and a later date. Record what was planned, what was chosen and what is left. A smaller scope that passes does not meet the original objective.

When a joined test fails, both sides look at the same failure together. Cut polish from the scope. Leave the goal and the Definition of Done alone.

When the contract cannot express what was agreed, stop the work that builds on it. The architect and the owner settle the promise first, as a design change that they accept before the work goes on. Does a return count from the day the customer asks for it, or from the day the warehouse gets it? No interface can answer that.

When something that users already have fails at a crossing, put the work in this order:

1. Hold new use, sending and retries on the affected path.
2. Find out which versions run, and which older ones could start again and pick up waiting work.
3. Show that the unaffected path still works. When the two cannot be separated, hold both until they can.
4. Keep what users already have, such as orders and payments.
5. Match the waiting items with the present data, and with what the other side has already accepted. Only then retry. No answer can still mean accepted, and accepted does not yet mean that the customer got it.
6. Repeat the exact failure in a rehearsal before you lift the hold.
7. Reopen the ticket with the exact failure, what it touches, and what has to be true before the change goes out again.

Going back to an older version changes only what runs from now on. It does not call back a message that was sent.

### Close

- Close a crossing when the real combination has passed and the record names its versions. Close the change when its users have it, and somebody has seen that it works for them.
- Look at the next similar change. Did the first joined test come earlier? Did the wait get shorter? If it needs the same help at the same point, the teams are still tied there. The best proof is a change that goes through while the scarce expert is away, or while the other side stays on its present version.
- When trouble shows up earlier, and the wait stays as long because nobody gets a test window, get better access before you plan more.
- In a framework, this look belongs in the Nexus Sprint Retrospective, the Overall Retrospective, or Inspect and Adapt.
- Compare fairly. Count every change that was there at the start, with the blocked, dropped and open ones, at the same cutoff. Look at the time to the first joined test, the wait for suppliers and decisions, the time spent coordinating and checking, the rework, and the faults that reached users. Note what else changed, such as supplier access or the kind of work.
- End a shared event when the contract is stable, the joined test can be repeated, and the teams settle ordinary requests themselves. Keep the test. Call the other side together again when a version or an outside decision changes.

## What changes for the other roles

- **Owner.** Orders the work across the teams. Accepts a smaller scope or a later date. Says who can commit a supplier, and who can release.
- **Architect.** Settles what each side of a crossing promises, before anybody builds on it. Gives a shared rule one home. Changes the design first when the contract cannot express what was agreed.
- **Developer.** Takes the whole slice where that is possible. Runs the joined test with the other side, and reports the versions with the result. Marks every result that came from a stand-in. Reports a contract that does not fit, and does not bend it alone.
- **Design engineer.** Traces every reader and writer of a shared contract, while the change is still a draft. Returns the missed paths, with the version that was read. Checks them again when the contract changes.

## Watch for

| What you see | Check first | Then |
| --- | --- | --- |
| Every part is green, and users still get the old result | Which versions and which waiting messages really ran. Was that combination ever tested? | Add it to the joined test. Keep the change closed until it passes |
| The Nexus Integration Team does all the integration, or the reviews show unrelated work | The Nexus Sprint Goal, and who can run the combined tests | Give the teams the missing skill or access. Go back to one review of the whole |
| It is called LeSS, and features still wait for the screen team, the data team and a go-between | One feature on its way through the queues, and who can talk to its users | Move enough skill and access into one team to finish a slice. See whether the next feature still queues |
| The planning board is on time, and the demos use stand-ins | Has the supplier acknowledged? Which PI Objective depends on it? | Forecast again from the real test window |
| A worker reports "tested", and the contract has changed since | The version, the environment and the test data of that run | Keep the result for that version. Ask for the smallest repeat on the present one |
| Requirement Areas have their own order, their own "done" or their own Sprint | Who orders the whole product | Go back to one order, one Definition of Done and one Sprint |
| The numbers got better after a replan | Which changes were dropped, moved or still open at the cutoff | Count them all again |

## Done when

- Every crossing is gone, or has a record with a condition, a provider and a joined test.
- The joined test has passed with the real counterpart, and the record names the versions.
- The planned scope, the chosen scope and the rest can all be read on the ticket.
- Somebody has seen the change work for the people who got it.
- The next similar change has shown whether the arrangement helps.
- Every shared event that is left has a reason that still holds.

## Then open

- `cache/teams/which_one_fits_coordinating_teams.md`: when the arrangement is not chosen yet.
- `cache/agile/scrum.md`: before Nexus or LeSS, because both build on it.
- `cache/teams/team_topologies.md`: when the wait follows the team boundary.
- `cache/contracts/which_one_fits_interfaces_across_teams.md`: when two teams need an agreement about an interface. The architect offers that choice.
- `cache/practices/ci_cd.md`: when the parts are combined too seldom.
- `cache/agile/kanban.md`: when work piles up at a check or an outside test.
- `cache/agile/which_one_fits_one_person_and_several_agents.md`: when it is one owner with several agents.
