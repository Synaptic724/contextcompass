# ITIL 4: planning version

Purpose
- Run a live service by ITIL 4 for an owner who wants it, with the tickets and documents that the team already has.

Use it when
- The owner says "We work by ITIL here", or a contract or their IT department expects its names and records
- You take over a service with ITIL's boards and forms, and nobody can say what they are good for
- `cache/running/which_one_fits_how_much_process.md` has pointed to a few practices from ITIL 4

ITIL is guidance on looking after a service. It has names and ideas, and no fixed steps, forms or tools. This team already does much of what it describes. So show the owner where each thing is, close the gaps that real cases show, and keep everything else out.

## Don't use it when
- Nobody has asked for it, and nothing keeps going wrong. The service ticket is enough (`subjects/look_after_a_live_service.md`).
- Nobody depends on the software yet. Finding out what to build comes first.
- Somebody wants a certificate. ITIL sets no requirements that an auditor could check, so nobody can be "ITIL compliant". Its exams are for people. Its Maturity Model can end in a certificate, which says how well an organization looks after its services, and not that it follows ITIL. Open `cache/promises/which_one_fits_certification.md`.
- One part keeps failing, and the team owns it. Repair that part. A new practice adds work before it changes anything there.
- Nobody has time to look after a practice. Then a checklist on one page is more honest.

## Ask first
Ask the owner one question at a time:
1. **What should ITIL do for you?** The table below says what follows from the answer.
2. **Which edition?** This page is about ITIL 4. Take that one when the owner has no preference. You recognize ITIL (Version 5) by its lifecycle of eight stages: Discover, Design, Acquire, Build, Transition, Operate, Deliver and Support. ITIL 4 has no such stages. It has a service value chain of six activities, such as Engage and Obtain/build. The two lists overlap and aren't the same, so never mix them in one picture. When the owner's people use Version 5, work from their text.
3. **What is there already, and which decision does it serve?** Watch how the work really goes, and not only what is written about it. Keep what works. Before you take a step out, find out what it protects.
4. **Who may say yes to which change?** When a board does, ask which changes it really has to see.
5. **Who is the customer, who uses it, and who pays?** Each of them asks something else: does it bring the result, can I work with it, and is it worth the money? One owner can be all three. Then ask all three questions.

| The owner says | What you do |
| --- | --- |
| "My people know its words" | Put its names beside ours, with the first table under "How to run it". Nothing else changes |
| "Our IT department wants its records" | Ask for their forms, and what each field decides. Add what is missing to our tickets |
| "Things keep getting lost" | Follow those cases, and choose the practices that they need |
| "I want it done properly" | Keep the seven rules below, each as light as it can be |

## The rules that make it what it is
Whoever reads "we follow ITIL 4" may expect these seven things. Each may be very light, and none may be missing.

1. **The edition is named, and the official names are used.** Words of our own stand beside them, and never in their place. Otherwise somebody who knows ITIL can't tell what you mean.
2. **Value is judged by the people affected.** The service is described by the result that they want, and at least partly measured there. "Sent" and "closed" only say what the team put out.
3. **The service value system has all five parts.** Governance is the owner, with the design and `live_system.md`. The guiding principles help you decide how much is enough. The service value chain runs through the team's loops. The practices stand on your practice map (step 4 of the plan). Continual improvement is the list for the next version.
4. **The seven guiding principles are weighed together.** They aren't votes. Five in favor don't outweigh one that shows a real danger. A firm rule, such as privacy, comes before all of them.
5. **Each important service is looked at from all four dimensions** (step 2 of the plan).
6. **A practice is an ability that somebody answers for.** It isn't a department, a form or a kind of ticket. When the people, the knowledge, the tool or the way to reach a supplier is missing, the practice is missing too, however good its form is.
7. **Work may go back.** The activities combine into value streams, which are the ways that real cases take. They aren't a row of sign-offs.

**Everything else may vary:** tools, forms, titles, how many practices you name, and whether there is a board. So "because that's ITIL" is never a reason for one of them.

These are the principles by their official names, and how each one gets misused:

| Guiding principle | Misused, it turns into this |
| --- | --- |
| Focus on value | Value is whatever the loudest person wants |
| Start where you are | Everything stays as it is |
| Progress iteratively with feedback | Small steps, and nobody looks at the last one before the next |
| Collaborate and promote visibility | Everybody sees everything, also what only some should see |
| Think and work holistically | Everything gets analyzed before anything gets done |
| Keep it simple and practical | A step is dropped, and nobody knew what it protected |
| Optimize and automate | A muddle gets automated, or a decision that needs a person loses that person |

## How to run it with this team
**One place for each name.** Never open a second record for something that has a ticket. When the owner's form asks for more, add a line to ours.

| ITIL 4 calls it | The team has it in | Careful |
| --- | --- | --- |
| Service Desk | The one place where people turn to, and whoever reads it every day | It's only as good as the answer behind it |
| Service Request Management | "A request" at the door (`team_onboarding/default/software_development/general/team/running_loop.md`), with its steps in "Running It" | An account with the usual rights is a request. A new kind of rights is a change |
| Monitoring and Event Management | The check from outside, and the alarms | It has to see what people receive, and not only what was sent |
| Incident Management | `team_onboarding/default/software_development/general/team/incident_loop.md`, and its ticket | ITIL's incident is any unplanned interruption or loss of quality. Ours is harm now. When the owner counts incidents, count the defects that people met as well. Their work stays in the build loop |
| Problem Management | The ticket that asks why | It stays open when the incident closes. ITIL's known error is analyzed and not solved yet. It's our known fault once the owner agrees to live with it |
| Change Enablement | The yes: a line in `live_system.md`, or the owner's own | Its schedule is the days on the open release tickets. You can't approve a supplier's change, so ask for notice of it |
| Deployment Management, Release Management | "Install" and "Open" in `team_onboarding/default/software_development/general/team/release_loop.md` | With the yes, that's three questions: may it happen, is it installed, and who has it? |
| Service Validation and Testing | The tests of the build loop, and "Get ready", "Try it" and "Look" in the release loop | A change can be checked and rehearsed, and still fail in the one case that no stage had |
| Service Level Management | The promise on the service ticket (its SLA), and the monthly page | ITIL wants goals for utility (does it do the job?), warranty (can people rely on it?) and experience (what is it like to use?) |
| Supplier Management | The suppliers on the service ticket | Put what they promise next to what you need. The gap is yours |
| Information Security Management | What the design promises about private data, and "Who can get in" on the calendar | It's part of every change. In a public repository, a fault that somebody could use never stands on a ticket |
| Service Continuity Management | Section 6 of the HLD, and putting a backup back | A plan counts once somebody has tried it |
| Service Configuration Management, Knowledge Management | What is live, on the service ticket. "Running It", and the other context docs | The running system counts, and not the list |
| Continual Improvement | The list for the next version | Each entry says beforehand what will show that it worked |
| Business Analysis, Architecture Management, Software Development and Management | `team_onboarding/default/software_development/general/team/design_loop.md` and `team_onboarding/default/software_development/general/team/build_loop.md` | The development cycle in the settings stays as it is |

There are 34 practices, and nobody needs all of them at full strength. The others get a name here when a case needs one.

**Plan**
1. Bring the service ticket up to date. It's ITIL's service description already.
2. Follow two or three real cases from the first word to the result, with every wait. Ask at each step, from ITIL's four dimensions:
   - Organizations and people: who takes it, and who stands in?
   - Information and technology: what do we see, that it was sent or that it came?
   - Partners and suppliers: what have they really promised, and who reads their notices?
   - Value streams and processes: where does it wait, and where does it go back?
3. Choose practices from these cases, and not from the list of 34. Which ability did the case need, and which failure would hurt most?
4. Write the practice map on the service ticket. Each line says who answers for the practice (such as "the owner", without a name), which role does the work, what it is here, and what is missing. Most practices are one habit and one page. When nobody answers for one, that's a gap.
5. Put the decision to the owner: what it's for, what is there, what you add, what it costs, when you look again, and what would turn it around. Light ITIL costs a few pages and habits. A tool, training and the licensed guides cost extra. For example: "No return should get lost between the shop and the parcel service. We keep our tickets and the shared mailbox. We add Supplier Management and Problem Management, and no board and no new tool. On April 1, we look at the incidents, how long customers waited, and which changes went wrong. A second warehouse would change this." The answer goes on the service ticket.
6. Turn each gap into a piece with a name and a day.

Stop when the next addition wouldn't change a decision.

**Get ready.** Sort the changes with the owner before the next one goes out. ITIL 4 has three types:

| Type | What it means | Here |
| --- | --- | --- |
| Standard change | Low risk, well understood, and authorized in advance | A standing yes in `live_system.md`. What the team may do when something does harm belongs here too, such as a way around that has been tried out |
| Normal change | Looked at and authorized by itself. It doesn't mean "routine" | The owner's yes to this one action, on the release ticket |
| Emergency change | Has to happen as soon as possible | The same yes, asked for at once. The plan, the check and the patches come afterward. Nobody gives the yes to themselves. When nobody can be reached who may give it, do what `live_system.md` allows, and nothing else |

- **ITIL 4 doesn't require a change advisory board** (a group that advises on changes). Where there is one, propose that it sees only the changes whose risk needs it. Routine ones get a standing yes, which says what has to be shown first, such as green checks and a look by an agent that didn't write it. When the board has agreed, the owner still says the yes to the developer who installs.
- **Priority comes from impact and urgency:** how much harm for how many, and how soon it lands or grows. When the owner wants levels, write them before the first incident. Take impact from the results that people count on, and urgency from the next moment at which it hurts, such as the evening pickup. Try them on a few past cases. Do they come out in the order in which you'd want to deal with them?

**Look**
- **Every month,** the page for the owner is ITIL's service level report. Don't write a second one.
- **Every quarter,** take the practice map, and ask what no form can answer:
  - What changed because of the last problem ticket?
  - What was taken off the list of standard changes?
  - Which number is closest to the people who use it, and what does it leave out?
  - Which improvement ended with a measured result?
  - What is installed, who has it, and who said yes?

  Records without these answers are ITIL's paperwork without its abilities. Repair the ability, or drop the record.
- **After three months,** look at the whole arrangement, with what you named in step 5. The levels of ITIL's Maturity Model help to say how good a practice is: at level 1, it works now and then. At level 2, it does its job every time, with a few basic steps. Both are a fair start for a small service. Raise the practice whose gap hurt.

**Replan** when something new comes. First correct what people get, then go through the four dimensions, then the supplier's line and the promise.

| What comes | What needs more weight |
| --- | --- |
| Payments | Information Security Management, Supplier Management, Risk Management and Service Financial Management. What the law asks for isn't covered here. Ask the owner |
| A new supplier, or something new to offer | Supplier Management, Service Level Management, and Service Validation and Testing |
| A second place or team | Service Desk, Knowledge Management, Workforce and Talent Management, and one calendar of changes for both |
| A finding that changes what the software is meant to do | None. It's a design change, and goes to the architect |
| A new edition of ITIL | None, until the owner wants to move. Then take one record at a time, and check the meaning. New labels on old records aren't a move |

**Close** it with the service ticket, once a year or with a new main version. Drop each practice and record that changed no decision and protects nothing. Carry open problems and improvements over, or drop them on purpose.

**Where ITIL counts on people,** this takes their place:
- For a practice owner who is there every day: a person answers, and a role does the work. The ticket carries it to the next session. So it says what has been checked, what is decided, who has what, and when the next look is.
- For somebody on duty: a person who gets the alarm. An agent is never on duty.
- For a weekly meeting: a ticket with the evidence, and one yes.
- For a colleague who knows what you mean: a question with limits. Name the records, the time up to which they count, and what to report as unknown. Say that the agent changes nothing, and writes to nobody.

## What changes for the other roles
They don't open this page. Put their line on the ticket when it counts.

| Role | What changes |
| --- | --- |
| Owner | Is ITIL's customer and sponsor. Is also the change authority, who may say yes to a type of change, unless `live_system.md` names somebody else. Agrees to each standard change. Answers for every practice that has no other person |
| Architect | Hears the owner's goals as utility, warranty and experience, and makes each one checkable in the design. Gets the finding of a problem ticket when it changes a promise. There is no extra sign-off for each activity |
| Developer | Names the type of change when asking for the yes, with its risks and the way back. Keeps installing and opening apart. Builds the alarm on what people receive. Code from an agent takes the same way as any other, and being sure isn't a yes |
| Design engineer | Keeps "Running It" true: the steps of each service request, and each known error with its workaround. Keeps the parts of the service and their settings in the context docs |

## Watch for
- **A board for every change.** Small changes wait days for a meeting that agrees to all of them.
- **Good numbers and unhappy people.** The report counts what was sent, leaves out what a supplier broke, or praises a fast answer that was wrong. Next to each speed, say what the answer achieved.
- **A problem ticket that closes with the incident.** Or an incident that stays open for weeks because somebody designs a repair.
- **"It's queued."** A review found the gap, and it has no name or no day.
- **An agent for each practice.** Then cases get lost between them. One agent can take a case through several practices, except where another one has to check.
- **Another company's boards and forms.** Ask which decision nobody owns here. Without an answer, they stay out.
- **A new tool before anybody has done the work once.** Nobody knows yet what is worth automating.
- **Problem tickets that seem to get younger.** Their average age falls whenever new ones come in. Count the solved ones, and the failures that came back.
- **An agent that takes "sent" for "arrived".** It makes that mistake with every case it handles. Give it the result to look at.

## Done when
- The owner finds each ITIL name in one place, and nothing is written down twice.
- The owner has agreed to every standard change.
- For each practice on the map, somebody can say who answers for it, and what it last changed.
- The day of the next look is set, and what would make it all heavier or lighter.

## Then open
- `cache/running/which_one_fits_how_much_process.md`: the owner isn't sure about ITIL, or names another method
- `subjects/look_after_a_live_service.md`: the service ticket and the monthly page
- `cache/practices/which_one_fits_approving_changes.md`: which change needs whose yes
- `cache/incidents/problem_management.md`, `cache/running/requests.md`, `cache/promises/service_levels.md` and `cache/promises/suppliers.md`: one practice in depth
- `cache/running/sre.md`: a measured goal that holds risky versions back
- `cache/running/which_one_fits_who_looks_after_it.md`: no person answers for a practice, or gets the alarm
- `working/put_a_decision_to_the_owner.md`: step 5 of the plan
