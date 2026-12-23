# Handing it over: planning version

Purpose
- Pass the running of the software to somebody else, duty by duty, until they can do it without the people who built it.

Use it when
- "From the first of the month, another team runs it. What do they need?"
- A plan ends, its team leaves, and people go on using what it built.
- They've had it for two weeks, and they still ask the builders every day.

## Don't use it when
- The team that built it goes on looking after it, and can do that in the hours that count. Then nothing changes hands, and the service ticket is enough.
- Nobody has decided who takes it: `cache/running/which_one_fits_who_looks_after_it.md`.
- One agent takes over from another one. That's `working/start_an_agent.md`.

## Ask first
- "Who can be reached in the hours that count?" It has to be a person. An agent looks only while its session is open.
- "What was promised earlier, and can still come back?" A refund for an old order, a guarantee, a complaint. List it by group and by version, also when nothing is open.
- "Who agrees to a risky change, who lives with a risk that is left, and who looks whether it helped?" That can be three people. A list of who is on duty answers none of it.
- "What would show you that they don't need the builders any more?" Look for something that can be seen, such as a failure that they repaired alone.
- "Who pays from that day on?" Suppliers, support and accounts go on costing money when the plan has ended.

## The rules that make it what it is
1. **Each duty has one holder at any moment.** With two, each one thinks that the other is on it. Or both repair the same case, and the money goes out twice.
2. **They may say no.** A list with a name beside each duty is only a request. A duty has changed hands when that person has tried it and said yes. When the yes has a condition, that condition gets a person and a day.
3. **They show that they can, and the builder stays silent.** When the builder shows it, that proves only that the builder can.
4. **A yes counts for one version,** with its settings and its guide. When one of them changes, the checks that it touches are done again.
5. **Old promises are duties too.** An empty list on that day proves nothing. Who handles a case depends on when it began, and not on when somebody asks.
6. **Help ends when something has been shown.** A date alone leaves a gap. Help without an end hides that nobody has taken it.

## How to run it with this team
**Plan.** Start while the design is still open. How somebody finds a case, and who reaches the supplier on a Saturday, has to be settled before anybody signs a contract. Then write one row for each duty on the ticket:

| Duty | What shows that they can |
| --- | --- |
| Answer the people who use it | They find the case behind a real question, and know who comes next |
| Notice that it's broken, and get it going again | The alarm reaches them. They get it going in the test place, with only "Running It" |
| Reach every supplier | They got through by the listed way, in the hours that count. A contract that promises it doesn't show it |
| Put a change live, and go back | They did both in the test place. `special_instructions/live_system.md` says who agrees |
| Put the data back | They restored a backup |
| Settle old cases | They took one from before the handover, found out what became of it, and settled it once |
| Keep the dates, and pay | The contracts, the accounts and the dates are with them, and the money is agreed |
| Look whether it helped | They can count it the same way again, and they have the day |
| Repair the code | They do it, or there is an agreed way back to the developers |

Each row also says who has the duty until then, what happens when they can't do it, and their yes with its day. Names, phone numbers and accounts go in the private folder.

**Get ready.** Rehearse more than a good day: a normal case, a failure, an old case, and a day on which the usual person is missing. Nobody explains the case beforehand. A new agent that has read only the docs is a good first try, because it finds what the guide leaves out. It doesn't replace the try by the people who take over.

**What agents can take.** They collect the duties, find the ones without a name, write the guide, and play the failure. A duty that needs somebody awake, a signature, or somebody who answers for the result belongs to a person.

**Look.** When it goes step by step, they watch first (shadowing). Then they do it with a builder beside them, and then alone. At each step, the ticket says who goes first when something breaks. When they still ask every day, sort the questions:

| They ask because | What it becomes |
| --- | --- |
| "Running It" doesn't say it | The design engineer adds it, and they try it again |
| They can't get in | The owner gives them access |
| They may not decide it | The owner says who may |
| Nobody gave them that duty | A new row, with its own yes |
| The code is wrong | A defect. It goes the agreed way, and it isn't a gap in the handover |

**Replan.** When they can't do a duty, or say no, it stays where it is. The rest can go only when both sides and the owner agree on the split: who pays for what stays, until when, and how the builders keep the access for it. Calling it "step by step" closes no gap. When nobody takes a duty, the owner chooses: find somebody, promise less, or switch that part off.

**Close.** They say yes in their own words (service acceptance): to which duties, and for which version. Access that the builders no longer need ends, and somebody tries it. The service ticket gets the new name, and the owner changes `live_system.md`. Whatever is still open has a person who took it. Then your plan can end, and the software goes on.

## What changes for the other roles
- **Architect:** section 6 of the HLD says who runs it, and what they have to be able to do.
- **Developer:** rehearses one failure with them, and brings out what only the builders do by hand.
- **Design engineer:** writes "Running It" for somebody who has never seen the code.
- **Owner:** says who takes it, gives and ends the access, and decides when somebody says no. What a law says about other people seeing the data isn't covered here. They have to find that out before anybody gets in.

## Watch for
- A date and a folder, and nothing else.
- A signed list, or a training that everybody attended. That shows who was there, and not who can do it.
- The builders are still the only ones who can repair it, and nobody agreed to that.
- "The team has it." A duty belongs to a person, and not to a mailbox.
- A good first week without a failure. It says nothing about the first Saturday on which something breaks.

## Done when
- Each duty has one person, who has done it without the builders and said yes.
- They have handled one failure and one old case alone.
- What the builders still do is agreed, and has a day on which somebody looks again.
- Access that the builders no longer need is closed, and somebody has tried it.

## Then open
- `subjects/look_after_a_live_service.md` for what they do from now on.
- `cache/promises/suppliers.md` when a contract changes hands.
- `cache/running/what_runs_out.md` for the dates that they take over.
- `working/close_a_plan.md` when your plan ends with it.
- `cache/running/did_it_help.md` for the look that comes later.
- `cache/running/switch_off.md` when nobody takes it.
