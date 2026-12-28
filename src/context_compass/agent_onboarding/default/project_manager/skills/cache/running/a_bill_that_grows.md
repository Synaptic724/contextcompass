# A bill that grows: planning version

Purpose
- Find out why running the software costs more, and bring the owner a choice before the next bill comes.

Use it when
- "Why did it cost twice as much this month?"
- A budget alarm has come, and nobody knows what to do about it.
- The cost goes up every month, and the number of customers doesn't.

Don't use it when
- You estimate what something will cost, or hold the spending of a plan against its limit: `subjects/what_it_costs.md`.
- A supplier has announced a new price or new terms: `cache/promises/suppliers.md`.
- Something runs that nobody here has started. Somebody may have a key of yours, and the bill is only the first sign. Tell only the owner, and open `cache/incidents/security_incident.md`.

Ask first
- The owner: "From which amount on do you want to hear about it? And at which one does it have to stop, even if customers notice?" Those are two numbers. Without the second, nobody may stop anything while the owner sleeps.
- The developer: "What does it cost in an hour right now, and on which day did that begin?"
- Yourself: What went live or was switched on shortly before that day?

The rules that make it what it is
1. **Ask how fast it grows before you ask why.** The cost of an hour, times the hours until somebody looks again, tells you whether it can wait until tomorrow.
2. **More money isn't a fault by itself.** Divide it by what people get, such as the cost of one order. If that stays the same, you're growing.
3. **An ordinary budget is a letter, and not a lock.** It arrives hours late, sometimes a day, and everything goes on running. Ask of each limit: does it stop or only tell, how late, what goes on running, and who else stops with it?
4. **Stopping something to save money changes the live system.** It takes the owner's yes, or a line in `special_instructions/live_system.md` that covers it. Deleting takes a yes of its own.
5. **Each cause has its own way out.** So nobody saves anywhere before the cause is known. The one exception is what grows by the hour.

| What the bill shows | What it often is | What comes next |
| --- | --- | --- |
| It grows with the customers, and each one costs the same | Growth | The owner looks at the price. The architect says what would make each one cheaper |
| A jump on one day | A release, a loop, or a test that still runs | The developer, today |
| A jump on the first of a month, with the same use | A free credit is used up, a discount has ended, or an old version costs extra now | The owner chooses: pay, or a piece in the plan |
| A little more each month, with the same customers | Files, backups and logs that nobody ever deletes | The architect and the owner say how long each kind is kept. The developer builds it |
| One high day, and then as before | A payment for the whole year | Nothing. Spread it over the year when you compare |

How to run it with this team
- **Plan.** When it grows by the hour, run it like an incident (`team_onboarding/default/software_development/general/team/incident_loop.md`): one developer, the smallest step, the owner's yes. Everything else is a small ticket with a day on it.
- **Get ready.** Name two times that can be compared, such as the last seven days and the seven before. Put beside them what went live in between.
- **Look.** Bring the owner three amounts: an ordinary month, this month if nothing changes, and what each way out saves and takes in work. Say how old the figures are.
- **Replan.** What nobody misses goes first, such as a test machine. What has to be designed comes after it. A contract for a year is cheaper only while you need the thing for that long. It goes on when you don't, and only the owner signs it.
- **Close.** Write the new ordinary amount on the service ticket, set the alarm by it, and look at the next bill.

What changes for the other roles
- **Developer:** finds the day and the line on the bill, proposes the smallest step, and builds a limit that stops.
- **Architect:** says what drives the cost, and what people see when a limit is reached.
- **Owner:** names the two amounts, and decides about price, contracts and what may be deleted.

Watch for
- "We have a budget" as the answer to "What stops it?"
- An alarm that has already come this month. Some come only once.
- A sum after credits. It hides what you'll pay when they're used up.
- A way out that costs more in hours than it saves in money.

Done when
- The owner knows the cause, the new ordinary amount, and what stops it next time.
- The next bill was what you said.

Then open
- `subjects/what_it_costs.md` for the monthly sum, and for the price of a way out.
- `cache/running/what_runs_out.md` when a trial, a credit or an old version was the cause.
- `cache/running/switch_off.md` for what nobody needs any more.
- `working/put_a_decision_to_the_owner.md` for the choice.
