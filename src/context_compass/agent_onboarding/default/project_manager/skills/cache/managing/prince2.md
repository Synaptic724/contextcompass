# PRINCE2: planning version

Purpose
- Run a project that is committed one stage at a time, delegate inside agreed limits, and bring a forecast outside a limit to the person who can still act on it.

Use it when
- The project runs on PRINCE2: the owner, a contract or the organization's rules name it.
- The owner wants to see evidence before committing the next portion of money.
- Several teams or suppliers need freedom to deliver, inside limits that somebody agreed.
- A forecast is about to pass a limit, and you need to know who has to hear it.

## Don't use it when
- One person has the information and the authority to decide in a short conversation. The plain way is enough: one short record with the purpose, the agreed result, the limit, who checks, who receives it, and the date for looking at the effect.
- The work is a steady flow of routine changes with a settled owner. That isn't a project. When every change becomes one, people stop reporting small problems.
- Nobody on the Board can answer before the last useful date. A Board in name only makes this worse. First find somebody who can decide in time, shorten the commitments, or avoid the risky dependency.
- Nobody can defend an estimate, or the purpose changes faster than a stage can be justified. Limits around a weak estimate mislead. Ask for a small investigation with a stop condition first.
- The same standing team already builds the result, runs it and follows its value.

If PRINCE2 is required and one of these is true, say so once, with the reason, and let the owner decide.

## Ask first
1. **Which edition, and does the exact wording matter?** This skill describes PRINCE2 Project Management, Version 7. Older texts say "themes" for the practices, and "Change" for the practice that is now called Issues. When a contract or a certificate depends on the wording, check the official text.
2. **Who speaks for the business, the users and the supplier?** Check that each one can commit what they answer for. Somebody can care about the result and have no say over the money.
3. **Who sets the limits for the whole project, and what do they keep for themselves?** Examples are contract terms, a higher budget and a promise to customers.
4. **When does a mistake become expensive to undo?** The answer tells you where the stages end.
5. **What evidence would make them stop?** If nothing would, the review at the end of a stage has no purpose.
6. **How fast can each of them answer, and by which route?** An exception can't wait for the next meeting.
7. **Who runs the result after the project, and who measures the benefit?** Both jobs outlive the project.

## The rules that make it what it is

**Seven principles.** They hold together, so check all seven.

| Principle | What it asks | What a break looks like |
| --- | --- | --- |
| Ensure continued business justification | Keep checking that there is a worthwhile and feasible reason to go on. Stop or change direction when it is gone | "We already paid for half of it" |
| Learn from experience | Look for earlier lessons, act on new ones, and leave usable ones | The same request for access goes out too late again |
| Define roles, responsibilities, and relationships | It is clear who decides, who contributes and how they work together | The named owner of a duty can't reach the supplier |
| Manage by stages | Commit in portions, with a review before each new one | A yes to the investigation is read as a yes to everything after it |
| Manage by exception | Give targets with some room. A forecast outside the room goes to the level that can act | Every small change goes to the Board, or a known overrun stays hidden until it happens |
| Focus on products | Agree the result, how to judge it and who accepts it, before work counts as progress | "Three weeks of integration", and nothing to show |
| Tailor to suit the project | Fit the controls, the detail and the reports to the people, the scale and the risk | A long meeting to read out what everybody can already see |

**Seven practices** run through the whole project: business case, organizing, plans, quality, risk, issues and progress. They aren't steps.

**The shape.** Starting up comes before the project. An initiation stage follows, and then at least one delivery stage. Closing belongs inside the last stage. A stage is a portion of commitment, and it can hold many Sprints and many releases.

**Three levels, each with its own tolerance.** Tolerance is the agreed room around a target. The target plus the room is the limit.

| Level | Set by | Held by | A forecast outside it goes to |
| --- | --- | --- | --- |
| Project | The business, which commissioned the project | The Board | The business, through the Board |
| Stage | The Board | You | The Board |
| Work package | You | The developer | You |

- **An exception is a forecast outside a limit, not an overrun.** Raise it while there is still something to choose. A forecast exactly at the limit is still inside.
- **One limit is enough.** When the money holds and the date doesn't, it is an exception. When every date holds and the agreed limit for risk doesn't, it is one too.
- **Compare at each level, and never add the room up.** One day for the package, two for the stage and four for the project don't make seven. The same delay uses room at several levels at once.
- **Room in time or money is no permission for anything else.** It doesn't cover a changed rule, a skipped check, a new contract or a moved contract date.
- **Nobody widens their own limits.** You can't widen the stage, and the Board can't widen the project. Calling the same work a new stage doesn't bring the authority back.
- **A forecast never changes the plan. Only an approval does.** Keep the approved target, the current forecast and the actual result side by side.
- **Put each limit where it is decided.** The seven aspects are time, cost, scope, quality, benefits, risk and sustainability. A benefit target doesn't belong on a developer's ticket. For scope, name what may be left out. That helps only when the result can still be accepted without it.

**The Board directs, and it doesn't vote.** It has three voices: the Project Executive for the business, the Senior User for the people who will use the result, and the Senior Supplier for those who deliver it. The Executive decides after hearing the other two. A failed acceptance test stays failed, whatever the Board would like.

**When the owner asks for PRINCE2 by name,** these stay, however small the project is:
- all seven principles and all seven practices, and attention to the people it affects
- a decision to start the initiation stage
- a business case that stays under review
- stages that somebody authorized, with tolerances that people can use
- products with a check and an acceptance
- a confirmed end

Free to change: the format, the meetings, the depth of the plans, the way of building, and who combines which roles. Two things stay apart: the Executive is never the Project Manager, and nobody assures their own work. Write down every adaptation in the PID, with four things: the condition, what you changed, what stays protected, and what would make you look again. When somebody with the authority already makes a check that you need, link to their decision instead of adding a second one. Filled-in documents don't prove that it is PRINCE2. When a team borrows only the tolerances, it should say exactly that.

## How to run it with this team

### Who is who

| Role | In this team |
| --- | --- |
| The business | Whoever commissioned the project and gave the Board its limits. It can be the owner |
| Project Executive | The owner, or the person they name. Owns the business case and decides. Never you |
| Senior User | A person who speaks for those who will use the result. Judges acceptance, and follows the benefits after the project |
| Senior Supplier | A person who can commit the capacity for building, and who gets commitments from outside suppliers |
| Project Manager | You |
| Team Manager | The developer who holds the ticket |
| Project Assurance | An independent look for the Board at cost, users and technology. Never by you, and never by the developer who built it. The architect's check of a plan and the design engineer's check of the code against the design are evidence for it |
| Project Support | You, by keeping the records on the tickets in order |

- When one person holds all three seats on the Board, ask whether the plain way is enough. If PRINCE2 stays, ask for the users' view and the supplier's view separately, and write both down.
- When the owner is the business and the Executive, the limit for the whole project is still a limit. Passing it takes a new decision, not a new date.

### Plan: starting up and initiating
1. **Ask for little first.** Confirm who can speak for the money, and get the Executive named. Look for lessons from earlier work. Write a short brief: the problem, an outline of the business case, the overall result and how it will be accepted, what is in and out, the approach, the people, and the big uncertainties. Ask the Board to pay for the initiation stage, with a fixed time and budget. A yes covers only that. A no at this point is a useful result too.
2. **Bring the design into initiation.** The architect works it out with the owner. `required_before_code` says how much of it. With `whole`, the design of the whole system comes before the first delivery stage. With `part` or `new_only`, design those parts when their stage is next. With `none`, PRINCE2 still needs a described result and a way to accept it.
3. **Build a business case that can fail.**
   - Follow the chain: the product, what people can do with it, what they really do, and the gain. The weak link is between "can" and "do". A rehearsal proves the first. Only real use proves the second.
   - Check it three ways: desirable for its value and its harm, viable with the resources and limits, and achievable with the people and the changes it needs.
   - Compare it with doing nothing and with a credible smaller option, over the same period and with the same assumptions.
   - Count the harm that you already know about (a dis-benefit), such as more work for a service desk.
   - Fix the measure and the starting value before the change.
   - Work out at which result the smaller option wins. A case can stay positive and still lose to it.
4. **Plan from products.** Describe the whole result and how it is accepted (project product description). Break it down (product breakdown structure). Describe each product: its purpose, its contents, properties that can be checked, how to check them, and who approves (product description). Put the products in order of dependency (product flow diagram). Only then estimate, assign and price.
   - The design entry already says what must stay true. Point to it, and add the check and the approver.
   - Something from outside, such as access to a supplier's test system, is an external product. Write down who supplies it and when it is usable. Don't plan it as your own work.
5. **Cut the stages by commitment.** Find the moment when a mistake becomes expensive to undo. Go back to the last point where evidence can still change the decision. End a stage there. Plan the next stage in detail, and the rest in outline.
6. **Put it together as the PID** (project initiation documentation): definition, organization, approach, business case, plans and controls. It points to the HLD and doesn't repeat it. The Board then decides two things: the project inside its limits, and the first delivery stage.
   - In Version 7 it also holds an approach for each of these, and a few lines can be enough: benefits, risks, issues, quality, communication, change management, commercial matters, sustainability, and digital and data. The approach for benefits says who measures what after the project.
   - Change management is about people who move to a new way of working. Change control is about altering something that was approved. Keep the two words apart.
   - Keep what was approved apart from what changes every day. The daily log, the lessons log and the registers of risks, issues, products and checks change every day. Together they are the project log.

### Get ready: the work package
A work package is a design ticket that you and the developer have both agreed to. It says:

| On the ticket | Example: a web shop starts to take gift cards from an outside issuer |
| --- | --- |
| Result | A customer can pay with a gift card, also when the issuer's answer never arrives |
| Inputs | Access to the issuer's test system by the end of day 10, confirmed by the issuer |
| Limits | Day 13, with one day of room. The cost, with its room |
| Not yours to change | The rule that a card is never charged twice, the test with the real issuer, the issuer's terms |
| Checks and approval | Send the same payment twice, and compare with the issuer's own records. Run by somebody who didn't write it. The Senior Supplier approves the technical result. The Senior User sees the service desk solve an unclear case |
| Reports | On days 8 and 11. At once when the forecast passes day 14 |
| Return | The version, the matched records, known gaps, and the confirmed context docs |

- The developer's plan answers one question: can I accept this, with these inputs and these limits? If not, the package comes back to you before there is code.
- The order of the tasks inside a package is the developer's.
- Ask the party who supplies an outside input, and ask before the day you need it. When the date gets uncertain, check again sooner.
- A change budget pays for changes that somebody authorized. It authorizes nothing by itself. If you may approve small changes, write down which kind, up to how much, and what is excluded at any price.

### Look: controlling the stage
- **Two rhythms.** At agreed times the ticket tells you how a package is doing (checkpoint report), and you tell the Board how the stage and the project are doing (highlight report). Draw both from the same records. On an event, act at once. An exception never waits for the next report.
- **Ask what was proved.** "Tests pass" is half an answer. Ask which check, on which version, against the real thing or a stand-in, what is still missing, and what that means for the next decision.
- **A pass stays with what was tested.** A pass against a stand-in proves the stand-in. A pass on an old version belongs to the old version. When the version changes, decide which checks to repeat.
- **Keep the state of a product apart from the state of its checks.** One passed check doesn't finish a product. Technical approval, acceptance by the users and permission to go live are three separate answers.
- **Look at the oldest open item, not at the number of closed ones.** Nine quick tickets say nothing about the tenth, which waits for a supplier.
- **When the running system fails,** the people who run it lead the repair. Find out whom it takes away from the project, and make a new forecast.

**Sort what comes in.** One event can be several of these, and each needs its own answer.

| What it is | How you know | What you do |
| --- | --- | --- |
| Risk | It may happen | Write the cause, the event and the effect. Give it an owner, an action and a date for the next look |
| Problem or concern | It is here, and the agreement still stands | Fix it inside the agreed work, and repeat the check that failed |
| Off-specification | The product doesn't do what was agreed, or never will | Correct it, replace it, ask for a concession where that is allowed, or stop. A concession is an explicit yes to one stated departure |
| Request for change | Somebody wants something other than what was agreed | Compare it with the agreement. Get a decision before any work starts |
| Business opportunity | Something is offered that could help | Compare what it saves with what it displaces |
| Event outside the project | A supplier moves a date, for example | Record the notice, then check the forecast |
| Exception | A forecast is outside a limit | Go to "Replan" at once |

Look at risks together. Two risks that need the same reviewer are worse than they look one by one. One delay that shows up in two risks is still one delay.

Not every question for the Board is an exception. A new rule goes to the Board because you may not approve it, even when the plan is fine. Then nobody needs an exception plan.

### Replan: the exception
1. Rebuild the forecast from the dependency that moved. Take the latest input, then add the work that has to follow it. A new date replaces the old one, so don't add up the announcements.
2. Compare it with the limit at every level.
3. Act at the level where it breaks.

**Example.** The gift card package needs three days after the issuer opens its test system. Then the joint checks take four days, and the last stage takes ten. Bold means outside the limit.

| Access at the end of | Package: target 13, limit 14 | Stage: target 17, limit 19 | Project: target 27, limit 31 | Who acts |
| --- | --- | --- | --- | --- |
| Day 10 | 13 | 17 | 27 | Nobody. This is the plan |
| Day 11 | 14 | 18 | 28 | The developer reorders the work and tells you |
| Day 12 | **15** | 19 | 29 | If all other limits hold, you agree a new package with the developer. The stage target stays. The Board reads it in the next report |
| Day 14 | **17** | **21** | 31 | You send the Board an exception report now |
| Day 15 | **18** | **22** | **32** | You report to the Board now, and the Board takes it to the business |

4. **Exception report.** It asks for a direction. Give the cause, the effect on the stage, the project and the business case, the options, your recommendation, and the last useful date for an answer. Put stopping and the smaller option among the options. Until the answer comes, start nothing that needs more authority.
5. **The Board answers.** It can ask for more, use its own room to move the stage limits, choose another route, ask for an exception plan, or close the project.
6. **Exception plan, only when the Board asks for one.** It replaces the rest of the stage plan or the project plan. Start from what is done and spent, so that nothing is paid for twice. It counts from its approval, not from the day you wrote it. A package doesn't get one. You agree it again with the developer.
7. Agree the remaining packages again with the developers. Keep the old plan and the difference.

**A contract is its own line.** When a supplier owes a date by contract, keep three facts apart: the contract date, the supplier's latest forecast, and the date in your package. Only the people with authority over the contract can change the first one. The Board's yes to a new stage date doesn't change the contract, and a letter about the contract doesn't replace the exception report.

### Close: the stage, then the project
**Before a stage ends,** ask for the next commitment with:
- what is ready, with its evidence, and what isn't
- time and cost against the original plan, and against any approved replacement
- risks, issues and lessons
- the business case, worked out again. For the decision, compare only future costs and gains, because money that is spent is spent in every option. Report the full cost as well
- the plan for the next stage

**At the end of the project:**
1. Get the whole result accepted against its criteria.
2. Hand over every duty that goes on: running it, open cases, support, remaining risks, measurements. The receiver has tried it and accepted exactly this. A name on a list is only a request. When nobody takes an open risk, bring it back to the Board.
3. Compare the result with the original goals and with the approved changes.
4. Give the benefit reviews to somebody who stays, with the measure, the dates and access to the data. A project can close well and miss its benefit. What to do then is up to the business.
5. Write lessons that say what to do, and when. "Get a dated test session from the supplier before you reserve the reviewers" helps the next project.
6. Recommend the closure. The Board decides it.

**When the project stops early,** record what is finished and what is dropped, keep what can be used, cancel commitments through the people who may do that, and settle what is owed. Don't report a goal as met because the shutdown was orderly.

### Because the workers are agents
- **Authority.** Being able to prepare a decision gives an agent no authority to make it. An agent decides only what somebody with the authority has delegated to it. Board members are people.
- **Silence.** A ticket without comments approves nothing. Ask, and write down who answered and when.
- **Memory.** An agent that comes back has forgotten the conversation. It has to find the approved plan, the limits, the last confirmed result and the next open decision in writing. If one of them is missing, repair that before you hand out more work.
- **Speed.** Agents shorten the drafting. A supplier's slot, a rehearsal with real users, an independent check and an answer from the owner take as long as before. Build the forecast from those. When drafts pile up in front of a check, look at the age of the waiting work.
- **Side by side.** Every agent holds one ticket, and all of them share one folder. Two packages run side by side only when they have different agents, touch different files, and don't need the same reviewer or test system. Otherwise plan them one after the other.
- **Meetings.** Nobody needs a meeting to hear what is on the tickets. Keep the decision, with a name and a date, and a direct route for what is urgent.
- **People.** The rules about people stay for the people: users, suppliers, and those who take the result over. Ask them to show you their last real case. Ask who is missing. Don't blame anybody for bad news, or the next problem won't reach you.

### With Sprints or a flow
- The Board buys a result with conditions. It doesn't choose what goes into a Sprint. When the Board or a contract takes that freedom away, say so, and don't call it Scrum.
- The Product Owner orders the work inside that commitment. Reordering can't change an approved promise.
- A Sprint Review can inform the Board. It doesn't replace the stage decision or the decision to go live.
- When a stage ends in the middle of a Sprint, the Sprint keeps its length. Fill it with work that is already authorized.
- In a flow, don't turn the usual time for internal work into a forecast for a supplier's date.

## What changes for the other roles
They have no version of this skill, so put what they need on the ticket.
- **Owner:** decides at fixed points: the investigation, the project with its first stage, every further stage, every exception, and the end. Stays out of the daily work in between. Has to answer in the agreed time, or give you another route.
- **Architect:** checks the developer's plan against the design, as always. That check says nothing about time or money. When a pushback would change a promise in the design, treat it as a request for change. The owner and the architect settle the promise. You settle what it does to time, cost and scope, and the Board does when it passes your limits. Work starts after both answers.
- **Developer:** accepts the package with a plan, or sends it back with the reason. Reports a forecast outside the limits at once, before the date has passed. Never drops an agreed check to save a date.
- **Design engineer:** the check of the code against the design is independent evidence for a stage decision, when it names the version. A patch describes an approved change. It doesn't approve one.

## Watch for

| What you find | What is wrong | First repair |
| --- | --- | --- |
| The business case hasn't changed since the money came, although the costs did | The reason was a one-time request for money | Price what is left again, and ask the Executive whether to go on |
| After every delay, a new due date replaces the old one | A forecast is used as permission | Find the last approved target, and who agreed to each new one |
| All reports look good, and an outside input isn't confirmed | Activity hides the uncertainty | Forecast the joint check from the real availability, and name who owns the uncertainty |
| The Board discusses details while somebody else changes a promise | Authority is spent on small things and bypassed on big ones | Write down again what is delegated. Find out who could approve the new promise |
| A routine fix waits for the Board longer than the fix takes | Too little is delegated | Look at the delegation again |
| A check against a stand-in is marked as the final acceptance | One proof stands in for another | Put the real check back, and name who accepts |
| The users hear about a change at launch | The Senior User exists on paper only | Let the people who will use it try it before it goes further |
| The code and the agreed rule differ | Off-specification, unless there is another approved decision | Check the current agreement and one case at the boundary. Then correct the code, or ask for a decision |
| The project is closed, and open duties belong to a team that is gone | Nobody receives them | Find an owner now, find the open cases, and get the handover confirmed |

**Repair in this order.** First protect the people who are already affected, and give open duties a receiver. Then find out what was approved, by whom, and on what evidence. Then make a new forecast and reopen the business case. Change the records last.

## Done when
- Before a stage starts: the Board's decision is written down with a name and a date. Every product has a check and an approver. Every outside input was confirmed by the party who supplies it.
- While it runs: the approved target, the forecast and the actual result can be read apart. No forecast outside a limit waits for a scheduled report.
- At the end: every duty that goes on has a person who tried it and accepted it. The benefit reviews have a measure, a date and an owner outside the project. The original plan is still readable beside every approved change.

## Then open
- `cache/managing/which_one_fits_project_governance.md` when the fit is in doubt.
- `cache/managing/project_management.md` for the craft that every method needs.
- `cache/managing/which_one_fits_project_forecast.md` when a date is in danger and the figures disagree.
- `cache/managing/pm2.md` when the hard part is getting people to work with the result.
- `cache/agile/scrum.md` or `cache/agile/kanban.md` when the team builds that way inside a stage.
- `subjects/cut_and_order_the_work.md` to turn products into tickets.
- `subjects/learn_from_a_finished_plan.md` at the end of a stage or of the project.
