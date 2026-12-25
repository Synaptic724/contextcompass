# Project management: planning version

Purpose
- Tie the owner's decisions, the promises to others and the work into one plan, while there is still time to change direction.

Use it when
- One change crosses promises that no single ticket holds together, such as a supplier, a fixed date, training and new running costs.
- The owner asks what it will cost, when it will be ready, and who decides what.
- A promise is in danger, and the owner needs a choice while there still is one.
- Someone else has to take over the result and run it.
- You take over a project midway, and its reports contradict each other.

## Don't use it when

- **One ordered list is enough.** The change keeps what was promised, fits the ordinary review and release, and needs no new promise from anyone. Making it a project only hands out duties that the team already has.
- **A lasting team can already decide it and keep it running.** It has the money, access to the users, one ordered list and someone who runs the result. Taking the change away from that team loses what the team knows.
- **One missing permission is the whole problem.** Fix that. A coordinator who can only pass on the status adds a wait.
- **The owner names PM² or PRINCE2.** Open that skill first. A named method has its own roles and rules, and this skill doesn't fulfill them. It only adds the craft, such as estimates, dependencies and buying.

Don't judge by the size of the code. Replacing a supplier can be a small change to the code and a large project, with a dated switch and old records that must stay readable.

| | An ordered list is enough when | A project helps when |
| --- | --- | --- |
| **Rules** | One familiar rule changes in a known service | The rules cross the owner's policy, a supplier's behavior, and duties that stay after the end |
| **People** | The team can reach everyone who decides and who runs it | Owners, sites or suppliers want different things. A team of three can already have this |
| **Change** | Small changes can be ordered and checked one by one | One change has to hold together over several releases |
| **Going back** | Few people see it, and undoing it leaves little behind | Undoing it means sorting out money, old records or promises to many users |
| **Proof** | The existing checks cover it | It needs a new contract, a new reviewer or new evidence |
| **Skills and time** | Someone capable has the time to hold it together, and has a deputy | The skills are scarce, and other work competes for them |
| **Money** | It fits the running budget | It pushes other plans aside, so it needs its own case, limit and review |

This skill goes around the development cycle and doesn't replace it. The `dev_cycle` setting says how the solution grows. No cycle brings a budget, a contract with a supplier or permission to go live.

## Ask first

Ask the owner. One person can hold several roles, so ask who makes each kind of decision, and not only for a name. The examples in this skill come from a parcel service that wants pickup lockers in a mall.

1. **"What should be different when this is done? What would you still want to change if we could never build it?"** This gives the purpose. It also brings up cheaper ways, such as a phone call before each delivery.
2. **"What is the smallest thing that might already do it?"** Price it as fairly as the big one, with the same period and capable people. Then ask which small change in the assumptions would turn the choice around.
3. **"Which step can't we take back cheaply?"** Signing a contract, taking real orders, switching off the old way. Learn what you need before that step, and put a decision point there.
4. **"What would make you stop?"** Write it down now, with the evidence that would show it.
5. **"Who may spend money, move the date, change what was promised, switch it on, and take it over? Up to which limit? Who decides when you are away?"** Then ask everyone who was named. A name in a table may only have been asked to help.
6. **"Which dates belong to someone else? When is the next chance if we miss one?"** A missed window can cost far more time than the delay that caused it.
7. **"Who runs it afterward, and who pays for that?"** Ask before anyone signs, because the answer can change what gets bought and built.
8. **"Who could be worse off, and how would we notice?"** Ask these people themselves. What the staff say about customers is a guess. Someone who gives up early never shows up in the records.

When people want different things, hear each side alone first, and ask what is behind the demand. "No lockers here" can mean no extra shift, or no blame for lost parcels. Compare a few solutions on the same cases, and take them to the one who decides. A vote blurs a decision that belongs to one person. No compromise may give up something that has to be protected.

## The rules that make it what it is

1. **It has a purpose, an end, and someone who answers for the money.** That is what allows someone to question the whole plan and stop the spending.
2. **Authority is given, never assumed.** Doing the work, answering for it and deciding about it are three things. If the one who decides is away, get a valid deputy or hold that one step, and let the permitted work go on. A confident technical opinion doesn't replace the missing permission. The reverse is true as well: inside the agreed design, a developer needs no permission to repair a broken test setup.
3. **Keep the baseline, the forecast and the commitment apart.** The baseline is the approved plan. The forecast is what you expect now. The commitment is what someone agreed to. A new forecast changes neither of the others. When a new baseline is approved, keep the old one and the reason, or nobody can explain the difference later.
4. **A decision point has to be able to change the decision.** It names the evidence, who decides, and the choices: go on, send it back for one more check, wait, or stop. "A good meeting on Friday" fits all four, so it tells a successor nothing. A date without a decision is only a milestone.
5. **Plan all of the work, once.** Include what isn't code: decisions, buying, a test environment, documents, rehearsal, switching on, the first days of watching, handover and closing. Keep one ordered list. With two lists, the same effort gets promised twice.
6. **A dependency names a result.** "We depend on the supplier" helps nobody. "The joined check can start when the test account shows whether a locker door opened" can be acted on.
7. **Evidence proves only what it examined.** A check against a stand-in tells you about the stand-in. A pass on one version doesn't cover a later one whose behavior changed. A page can be built exactly as agreed and still mislead the customer. A check that never ran is open.
8. **Spare time is shared.** Say which finish it was measured against. Don't promise the same day to the developer, the supplier and the reviewer.
9. **Time, money and permission are three questions.** Money that was set aside doesn't give you a qualified reviewer on Tuesday. A limit that isn't used up doesn't give you the right to spend the rest.
10. **Duties outlive the project.** Closing the project doesn't close a customer's case. Someone has to take over each open duty, and say yes to it.

**What you may cut.** Fit the effort to the uncertainty, to how hard a step is to undo, and to real obligations. Always keep these: a purpose and an end, someone who answers for the investment, written authority for the daily running, promises that can be kept, checks of progress and quality, a way to change or stop, and a place for the results and the open duties. The names of documents, the number of stages and the rhythm of reports can vary, unless a contract or a standard fixes them. Stop a report that has no reader and no decision, unless an obligation requires it.

## How to run it with this team

**What is different with agents**
- People meet to see where things stand. Here you look at the open tickets instead.
- People say when they have too much to do. Here you watch the review queue instead.
- People name a deputy. Here the test is whether a fresh agent can go on from the ticket alone.
- Forecast from accepted results, and not from how fast the work feels or how much code appears. Count the human time for checking and deciding as well.

**Plan**
1. **Write a charter with the owner, on one page.** It gives permission and sets the limits: what should change, what each stage may use, what isn't allowed yet, what has to be shown before the next stage, what you may change alone, what is left out, what acceptance needs, and who decides on switching on and on closing.

   > **Pickup lockers at the north mall**
   > We may find out whether lockers cut failed deliveries. After a second yes, we may open one locker wall. The aim is 150 fewer failed deliveries a month, without losing customers who can't use a locker.
   > Stage one: two weeks, at most $4,000. No binding orders and no real parcels. Before stage two we show the alternatives, the running costs, the locker maker's test, and what would make us stop. Both stages together: at most $15,000. Anything above that, and the yearly budget, stays with the owner.
   > The project manager may reorder the work. A new date, scope, quality level or cost goes to the owner. So does a forecast that breaks a limit, as soon as we know it.
   > Left out: the second mall, returns, parcels over 20 kg.
   > Acceptance needs a checked drop-off and pickup, ordinary delivery that still works, a rehearsed outage, and a depot that takes it over. Switching on needs its own yes. The owner closes the project, and reviews the gain with the depot after three months.

2. **Follow the result to the gain.** The lockers are the result (output). Customers who use them are the change (outcome). Fewer failed deliveries are the gain (benefit). Write down what would break each step. Then read the chain backward: it shows work that nobody needs, and conditions that nobody has arranged. Settle the measure before the start: who counts, over which period, who follows it, and what happens if it fails. Add one measure for the harm.
3. **Break down all of the work, once** (work breakdown structure). For each piece write who leads, what is in it, what other pieces supply, the demonstration that finishes it, and the estimate. Connect every promise in the design to a piece and to a check. The breakdown shows what the work is, and not which piece comes first.
4. **Connect the pieces by the results they need.** For each dependency write who gives, who receives, when you check it, and what you do if it fails. Some things only look like a dependency:
   - One part calls another while it runs. Check the interface, and what happens when it fails. The order of the work can stay free.
   - Two pieces need the same reviewer or test environment. That is a conflict over capacity. Neither needs the other's result.
   - Someone should look at it. Ask whether that is advice or a required yes.
   - Someone wants to know the result. Tell them, and add no waiting step.
   - "Wait three days." That can hide a supplier's work that nobody owns. Show it as a piece.
5. **Calculate the earliest finish.** Add up the longest chain of pieces that need each other (the critical path), with the decisions and the calendars of others in it. Then check that nobody and nothing is needed twice at the same time. Two pieces of 5 and 4 days side by side take 5 days. If both need the same test environment the whole time, they take 9.
6. **Put a decision point before every step that is hard to undo,** and test the riskiest assumption before it. Say that the locker maker's test works, but can't show whether a door really opened. The owner can ask for one more check, wait for another supplier, or stop.
7. **Plan the next stretch in detail and the rest roughly** (rolling wave planning). But reserve early whatever takes long to get, such as the supplier's test slot, the reviewer or the rehearsal.
8. **Give every estimate its basis:** what it covers, the method, the assumptions, what it leaves out, and the date. A quote, the money that is there and your forecast are three different numbers. Two estimates that rest on the same earlier job count as one. If the best and the worst case are far apart, find the fact that would settle it, such as "is the test account really reserved?". Keep money for named risks (contingency) apart from money for what nobody foresaw (management reserve), and write down who may release each. Neither pays for new wishes.
9. **List the few risks that someone can act on.** Write the cause that exists now, the event that may happen, and its effect. Give each risk one owner, the early work against it, the trigger that everyone can see, and the prepared answer. If nobody knows how likely it is, write "unknown" and get evidence. An average doesn't pay for one event: a one-in-four chance of a $600 repair averages $150, but when it happens you need $600 or another answer. Put risks with one common cause together, because they can strike at the same time and need the same fallback. Check whether the answer brings a new risk: opening every doubtful locker by hand can overload the depot. Once the event has happened, it is an issue. Fix it now.

**When something gets bought**
- You prepare the choice. The person who has the right to sign makes it.
- Decide which decisions stay on the owner's side, and who there can check what the supplier reports.
- Settle the mandatory conditions first, then compare the offers that meet them. A high total score doesn't make up for a missing mandatory condition.
- Ask for a demonstration of the failures: no answer, the same message twice, looking up an earlier case, help on a weekend.
- Price setup, use, support and leaving separately. Settle how you would leave before anyone signs.
- With a fixed price, a vague acceptance test turns into a dispute about extra payment. With payment by time, set a cap and a point to stop. With a price per use, ask what counts as one use.
- A signed contract, an account that works and a support contact who answers are three results. Put each one in the plan.
- A supplier can meet every written term and still leave the user without help. "We answer within 15 minutes" isn't "the customer gets the parcel before the mall closes". Put the result that the user needs into the terms.

**Get a piece ready.** Its design ticket says:
- the design entry, and the version of the design and the code that it starts from
- the result, who takes it, and the demonstration that finishes it: the normal case, the exact boundary, and one failure
- which parts it may change, and who joins it with the other pieces
- what it needs from others, and whether that is confirmed. A promise in a meeting is weaker than a reserved slot that can be tested
- each open question about what the software should do, marked "pending decision", with the name of who decides. A test must not settle it in silence
- what the developer may decide alone, and what has to come back

**Hand it out**
- Two tickets that change the same rule: settle what the rule means first. Give the shared change to one of them, and name who joins and tests both.
- Start only as much as can be checked. When drafts come faster than the reviewer can check them, one more worker can slow down the accepted results. Before you add one, compare similar work: time to acceptance, waiting for review, rework, cost and defects.
- Tell an agent that investigates what a useful answer contains: what it looked at, what it found, what it didn't check, and what follows if it missed something.
- Access isn't permission. An agent that can read the branch may not change what was promised, write to customers or accept an offer.

**Look**
1. Pick one moment. Results, costs and dates all have to be from that moment.
2. Start with the nearest unfinished result. Then check the cost, the work that is left and the promises from outside. Always do this before a step that can't be undone.
3. Ask of every claim what it proves:

   | What someone says | What it proves | What is still open |
   | --- | --- | --- |
   | "The change is merged" | This version is in the code | Whether it works with the real supplier |
   | "The supplier's side worked" | Their record shows it | Whether our side shows the same |
   | "All tests pass" | It holds for this version and these cases | Everything that a stand-in replaced |
   | "We are a day late" | One date has moved | Which one. The promised date can still hold |
   | "The staff are trained" | Someone told them | Whether they can do it with the instructions alone |
   | "It is approved" | Someone may switch it on | What is really on, for each group of users |

4. When a date changed, look at the tickets that depend on it. Do they use the new date? Having talked about it proves less than a changed plan.
5. When a worker is silent, look at the shared folder and the ticket, and ask the one who owns it. Check who has the authority now before you give the work to someone else. Silence proves neither that it is finished nor that it was given up.
6. Leave a record that a successor can use: what is approved, the last confirmed result and its version, what may go on, what must not happen yet, which answers are pending, what to check before the next step, who owns what, and the original plan. An agent that lost its memory is such a successor, and so are you.

Tell the owner at once when the forecast breaks a limit. Answer six questions: What was expected? What is verified? What is in danger? What does recovery cost? What would change the date? What do you need, from whom, by when, and what happens without an answer? Keep what you know about the cause apart from the cure that you prefer.

> The locker test should have been finished today. The maker's record shows that the door opened. Our page says "failed". The check of both sides together hasn't run. The fix takes two days and $600, and the reserve covers it. If the maker helps on Monday, the opening on the 14th holds. If not, the next chance is the 21st. Please decide by Friday: pay for the two days, or move the opening. Without an answer the lockers stay off.

Reading the money:
- Low spending can hide that too little was finished. Use earned value to see it, but only if each piece has a budget, the rule for credit was fixed before the start, and the costs are known up to the same day. Take the budget of the verified work. Compare it with its cost (cost variance), and with the budget of the work planned by now (schedule variance). Count failed attempts, and bills that haven't come yet.
- Both are in dollars. The delay in days comes from the critical path. The schedule variance goes back to zero once everything is finished, even if it was late. So keep the real dates.
- To forecast the total, estimate the work that is left again. Stretching today's cost rate to the end is only fair if the same trouble will go on.
- Without these numbers, don't calculate an index. Use results that were checked, and a new estimate of the work that is left.

**Replan**
1. Find out what changed. That decides who acts.

   | What changed | What it is | Who acts |
   | --- | --- | --- |
   | The order of the work, inside the limits | Ordinary planning | You |
   | The code breaks the agreed design | A defect. It isn't new scope just because the fix costs money | The developer fixes it and tests again |
   | The design itself allows a harmful result | A change of the design | The architect, with the owner |
   | A promised date, scope, cost or term | Change control | The owner, and whoever else owns those terms |
   | What people have to do differently | Training, watching them work, support | The one who runs the service |
   | What users can reach | Permission to go live | The one who was given that right |
   | The promise can't be kept at a reasonable cost | A question about the whole project | The owner changes it or stops it |

2. Is it a new wish or a gap? Look at the promise, not at the code. If the agreed scope has one mall, lockers in the second mall are a new wish. Write it down for later. Only the owner can make this project bigger. If the scope promised both malls, the same missing code is a gap in the delivery.
3. Put the options side by side: repair, wait, go without it, stop. For each one: the date, the cost, what is given up, and what stays behind.
4. Calculate the whole chain again. Don't add the delay to the old date. If opening is only possible on Mondays, ready on Friday makes the next Monday. Ready on Tuesday waits for the Monday after. Two working days of delay cost a week.
5. Shorten only the critical path, and only where it helps:
   - Overlap pieces that were planned one after the other (fast tracking). Count the risk of rework, and keep the joined check.
   - Buy more help (crashing). This works if the missing skill is what holds it up. More workers can't force an answer from outside, and can't split an approval.
   - Calculate again afterward. Another path may be the longest now.
6. Let the work go on that isn't affected. Keep the doubtful part switched off.
7. Get every yes before the extra work starts. The money, the contract and the design can need three different people.
8. Update everything that follows from it: the plan, the checks, the reserved slots, the instructions, and the one who takes over. The architect writes the design patch, and the design engineer the docs patch.
9. Check it. Repeat the failed case on the corrected version, then on the joined one. Close the request when the records are right. Close the defect only when the fix was shown to work.

If the owner says no, keep the old limit and the open forecast side by side. Don't cut the test to make the number fit, because that can make the acceptance worthless. Compare waiting, other terms with the supplier, and stopping.

**Close**
1. **Plan the handover while there are still choices.** The one who runs it needs time, money, access and instructions. These needs change what you build and buy.
2. **Test the one who takes over, not the one who wrote the instructions.** They handle a case that nobody explained beforehand, with the instructions alone. They recognize it, act within their rights, and check the effect.
3. **Let the receiver refuse.** If the listed weekend contact can't be reached, the honest answer is no, or a smaller start that everyone affected agrees to. Never write "risk accepted" for someone who wasn't asked.
4. **Keep four things apart:** installed (deployment), available to users (release), put back (rollback) and made good (compensation). Switching the lockers off doesn't empty them. The parcels inside are still owed to someone. So rehearse the stop: new use ends, and open duties stay visible.
5. **Write the closing report:**
   - what was accepted, by whom, on which version
   - dates and cost against the first baseline and against the approved budget. Say both: "$600 above the first estimate, because of one more test, and $400 below the budget". One number alone hides half of it
   - open work, each item with an owner who said yes and a next date. An item can only move over if its promise can still be kept
   - what was learned, as a check that someone repeats next time
   - what ends now, such as temporary access and reports, and who pays the running costs
   - who reviews the gain, when, and with which measure
6. **Don't claim the gain yet.** Later, use the first measure, the same group and the same length of time, and look at the harm too. If more parcels arrive and one group of customers lost out, report both. If some outcomes are unknown, calculate the best and the worst case. If your limit lies between them, find out more before you call it a success. If two changes came together, you can't tell which one helped.
7. **Close a stopped project as well.** Write which questions were answered, why it stopped, and what would open it again. Settle the costs, end the access, and tell everyone who expects it. If customers were already using it, arrange their support before you switch it off.

## What changes for the other roles

| Role | What changes | What stays with them |
| --- | --- | --- |
| **Owner** | Gets each choice while it is still open, with the date, the cost and what every option gives up | Money, promised dates, scope, going live, acceptance and stopping, unless the owner gave one of these to someone else |
| **Architect** | Says for every change whether it touches a promise in the design. Gets the finding when the design itself allows a harmful result | The design. You keep an open design question visible, and don't settle it |
| **Developer** | Reports a threatened date at once, even without a cure. Returns results with their version and evidence | How to build it, and the order of the technical work inside the ticket. A rule never changes just to make a test pass |
| **Design engineer** | The patch and the update of the context docs are planned work. Compares the approved terms, the design and the code when nobody knows who approved something | What the documents say about the code |

- With Scrum, take care of the promises to people outside. The Product Owner orders the work, and the developers plan their Sprint. An order of your own next to theirs, or tasks that you assign, breaks that.
- With Kanban, watch the waits and the number of started items. The flow can't decide how much uncertainty the owner should accept.
- With a phased plan, keep room for short trials where something unknown could overturn the plan. With short cycles, keep the fixed limits visible: money, safety and contracts.

## Watch for

| What you see | What it usually means | What to do |
| --- | --- | --- |
| "Almost done", look after look | No result was shown | Give credit only for a result that was shown. Split a long piece into results that can be checked |
| Three records with three dates | Nobody knows which one counts | Name the one that counts, bring the others in line, and stop the double reports |
| Extra time on every piece | It hides which delay threatens the finish | Find the one fact that decides, and settle it early |
| Two estimates agree | They may share the same wrong assumption | Ask what each one is based on |
| The scope grows, and nobody decided it | More work without more time or money (scope creep) | Take each addition to the owner. An approved and paid addition is fine |
| A "maybe" is planned as a yes | A pending answer became a plan | Write "conditional" next to the date until the answer is there |
| Everything has to go through you | You pass on messages, and decisions wait | Let people settle it directly. Keep what touches promises to others |
| A formal change board for every small edit | Control costs more than the risk | Ask which promise changes. If none does, the ordinary review is enough. A small edit that changes a promise needs its owner |
| The total looks good | One group may have lost | Look at each group and each channel |

When you take over a project in trouble, repair in this order:
1. **Protect the customers and what is owed to them.** Find out which version is really live, and who may stop new use.
2. **Find the decisions.** Lay the approved terms, the design, the contract and the live version side by side. Newer code proves neither a decision nor a mistake. Ask which one it is.
3. **Rebuild the work that is left,** at the speed of the reviewer you really have. Find the next decision, and the last moment when it can still be made.
4. **Try the smallest repair.** If two reports contradict each other, give both readers the same decision. If promises across suppliers still have no owner after that, try a dedicated coordinator with a written mandate.
5. **Check whether it helped,** under similar conditions: accepted changes, open duties, rework, and waiting for decisions. More drafts and more meetings prove little.

## Done when

- The owner can say what the project is for, what it may cost, and what would make them stop.
- Every promise in the design has a piece of work and a check, and the design and the context docs say what was really delivered.
- Every open dependency has a giver, a receiver, a date to check, and an answer if it fails.
- The forecast stands next to the first plan, with the reason for every change.
- The one who takes over has shown that they can run it, and has said yes.
- Every open item has an owner who agreed to it.
- Someone is named to review the gain and the harm, with the date and the measures.

## Then open

- `cache/managing/which_one_fits_project_coordination.md` before you add a project manager, or when a lighter arrangement may do.
- `cache/managing/which_one_fits_project_governance.md` when nobody is sure who approves money, stages and changes.
- `cache/managing/which_one_fits_project_forecast.md` when a date is slipping and the cause isn't clear.
- `cache/managing/pm2.md` or `cache/managing/prince2.md` when the owner or a contract names one.
- `subjects/cut_and_order_the_work.md` to cut the agreed design into pieces.
- `subjects/forecasts_and_promises.md` before you give the owner a date.
- `subjects/keep_work_flowing.md` when tickets wait and grow old.
- `subjects/learn_from_a_finished_plan.md` after closing.
- `cache/practices/which_one_fits_release_frequency_and_control.md` when the open question is how a checked version goes live.
