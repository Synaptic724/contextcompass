# Problem management: planning version

Purpose
- See what keeps going wrong, have the cause found, and then change it or live with it on purpose

Use it when
- The same part has failed before, whatever people call it
- One failure was serious, or a user noticed it before the team did
- Nobody was harmed yet, and a near miss, a test or a supplier shows that it can happen
- The cause is known, and the repair has to wait
- A way around has been in use for months
- The owner says: "Last time you also said that it won't happen again"

## Don't use it when

- It's doing harm right now. `team_onboarding/default/software_development/general/team/incident_loop.md` comes first.
- It happened once, it's understood, and nothing would change. One line on its ticket is enough.
- Nobody ever promised it. That's a wish, for the list of the next version.
- The question is how the team worked on a plan. That's `subjects/learn_from_a_finished_plan.md`. This one is about a fault in software that people use.

**The plain way** is a small fix that starts with a test that fails, and one line that names the part that failed. It's enough while failures don't come back, and nobody has to work around them.

When you can't tell yet, write one line on the service ticket, with a day on which you look again. Without the day, it's forgotten.

## Ask first

- Which part failed? That's often not the place where it hurt.
- Has that part failed before? Search the closed tickets too.
- Who is harmed each time, and how badly? How often can it happen?
- What gets lost while we wait, such as a log that is kept for two weeks?
- What will the search cost, and which work waits for it?

When several faults compete, these answers give the order. Write down the reason, and not a score.

## The rules that make it what it is

1. **The incident and the question why are two tickets.** The incident closes when nobody is harmed any more, and every case is settled or somebody has taken it. The cause can still be there.
2. **Look for patterns on purpose.** Each ticket looks fine by itself, and nobody reports that two of them belong together.
3. **Sort by the part that failed, and not by the words.** A broken price import is "wrong total" on one ticket, and "my coupon doesn't work" on the next. The same part is a reason to look. It doesn't prove that the cause is the same.
4. **Count every time that it happened, and not only the reports.** Reports show only what somebody noticed, so you misjudge how often it happens and what it costs.
5. **Ask what made it possible, and not who did it.** "An agent made a mistake" isn't a cause. What let the mistake through is one. A name leads to a reminder, and a reminder changes nothing. When the owner wants a name, say what was done, why it made sense at the time, and what would let it through again.
6. **This ticket allows no change by itself.** A repair goes through the build loop and a release. A new promise goes to the architect and the owner.
7. **It closes on proof, or on the owner's decision to live with it.** The day of the merge is neither.
8. **In a public repository, a fault that somebody could use never stands on a ticket.** Open `cache/incidents/security_incident.md`.

## How to run it with this team

In the method, one person stays with a problem until it's closed. Agents forget and get replaced, so here the ticket does that. Its first lines always hold the next step and whose turn it is. When it waits, they hold the day on which somebody looks again.

**Look**

1. Before an incident ticket closes, have the developer write down which part failed, beside where it hurt. Use the name that the part has in the design docs or the context docs. Otherwise one part gets three names, and nobody finds the pattern.
2. Search for that name in all tickets, the closed ones too. Do it again before each monthly page for the owner.
3. Sort what keeps coming in. A failure gets a ticket that asks why. A question that comes every week needs an answer where people look, or a change to what confuses them. A request that comes every week needs a way that is written down, or one that people can use by themselves.

**Open the ticket**

Open one for each cause that you suspect, and not one for each report. The form is `project-manager-problem.md`.

| Part of the form | What makes it good |
| --- | --- |
| What keeps happening | The words of the people who meet it, so that the next one finds it. Every time that it happened is a line, also the times without a report |
| What we know | Two or more possible causes side by side, and what speaks against each one. What nobody knows yet stands there too |
| What set it off, what made it possible, why nobody noticed sooner | Three different answers. The first one is rarely the place to change something |
| Until it's fixed | Somebody who wasn't there can follow it |
| What changes | Each change names what it does, and what would show that it helped |
| Closed when | How many chances have to go well, set before the change goes live |

**Get it ready**

1. Have everything saved today that will soon be gone.
2. Hand it to one developer, who opens `team_onboarding/default/software_development/engineer/subjects/find_the_cause.md`. The first result is the cause and what shows it, and not a repair.
3. Say which decision waits for the answer. They stop when knowing more wouldn't change it.
4. Then the architect says whether the code is wrong, the design, or neither.

**While it isn't repaired**

This is a known fault (known error). Write it down as soon as it helps somebody to act safely. The cause doesn't have to be shown yet, but say what is sure and what isn't. A safe way around (workaround) answers all of these:

- When does it apply, and how do you recognize that?
- Who may do it?
- What are the steps, and what has to come first?
- How do you see that it worked?
- When do you stop, because it's something else?
- What does it cost each time?
- Who looks again, and on which day?

Then see to these:

- **The owner agrees to the wait.** Tell them what can still go wrong until the repair is live, and what would make you ask again.
- **A step that changes the live system** needs the owner's yes, or a line in `live_system.md` that covers it. Standing on this ticket isn't enough.
- **No step may depend on an agent being awake.** A look every morning belongs to a person, or to a check that runs by itself and rings a person's phone.
- **The design engineer puts it in "Running It"** (`src_architecture.md`), where the next one looks. The day goes on the service ticket's calendar.
- **Each use gets a line on the ticket.** When it's used more and more, decide again.
- **A fault at a supplier has two halves.** Theirs: report it, and write down their number and the day that they named. Ours: notice it sooner, or have another way.

**Replan: change it, or live with it**

Sort the possible changes. One kind is rarely enough, because the next failure can have another trigger. At a shop where a payment went through and the order got lost:

| Kind | Example |
| --- | --- |
| It prevents | The order is saved before the payment starts |
| It limits | The shop takes no payment while orders can't be saved |
| It shows sooner | A check compares payments with orders every hour, and raises an alarm |
| It puts right | Whoever paid and has no order gets the order, or the money back |

- **The owner decides, and living with it is one of the options.** Put the costs side by side: the way around for a month, the last failures, and the repair. A repair brings something that doesn't happen, so it loses against every new feature when nobody shows this.
- **Living with it has a price and a day.** A way around that runs for months has become a second system, and it hangs on somebody's memory.
- **Keep what was turned down, with the reason.** Somebody will propose it again.
- **Each change gets its own ticket, with an end that can be seen.** "Improve the monitoring" has none. "In a test, the alarm rings within an hour when a payment has no order" has one.

**Close**

1. "Fixed" is four claims: it's installed, it was met again, it held, and nothing else got worse. Count the chances, and not the quiet days. Until the same situation has come up again, it's unknown.
2. Set the number of chances before you see results. Take more when a wrong "fixed" would do harm, or when nobody is sure how it fails.
3. Let an agent count that didn't build the change. With only one developer, you do it. Attach what was seen, because a status proves nothing.
4. Close when one of these is shown. The cause is gone, and the change was met and held. Or the harm is small enough, and the owner has accepted the rest. Or the part is gone, and somebody checked that nothing of it still runs.
5. Write down what would open it again, such as "a payment without an order", or "we change the payment provider".
6. Have the known fault taken out of "Running It". It stays on the closed ticket, with the day and the reason.
7. When it comes back, open the ticket again, or link a new one. Leave the old findings as they were. They were true for what was known then.
8. Before somebody changes the same part, look at its closed tickets. Their cases belong in the checks for the new change.

## What changes for the other roles

- **Developer:** finds the cause first. The repair is another piece of work.
- **Architect:** says what is wrong, the code or the design, and how far the change reaches.
- **Design engineer:** keeps the known faults in "Running It" true.
- **Owner:** says how much work this may take. Nobody else can agree to live with a fault.

## Watch for

- The ticket closes on the day that everything works again.
- Every failure has a ticket that asks why, and none of them links to another.
- Two tickets hold the same note: "Ran it again, works now." The retry hides something.
- A known fault has no day, or names a version that is gone.
- A small repair of the usual trigger closes the ticket, and nobody would notice the next one.
- Somebody reports how many tickets are open, and how old they are. Closing and splitting improve both. Say how often it came back, out of how many chances, who was harmed, and how long it took until somebody asked why.

## Done when

- The cause is shown, or the owner has agreed to live with it.
- The change is live, the same situation has come up again, and it held as often as the ticket asked for.
- The ticket says what would open it again.
- Whoever reported it has heard how it ended.

## Then open

- `cache/incidents/which_one_fits_how_far_a_change_should_reach.md` for the architect and the developer, when the cause is shown
- `working/put_a_decision_to_the_owner.md` for the choice between a change and living with it
- `cache/running/did_it_help.md` when you judge whether a change helped
- `cache/running/requests.md` when requests or questions keep coming back
- `cache/promises/suppliers.md` when the cause is at a supplier
- `cache/incidents/repair_wrong_data.md` when it left wrong data behind
- `cache/promises/which_one_fits_certification.md` when somebody outside asks for records like these
