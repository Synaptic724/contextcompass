# Constraint-based design: design version

Purpose
- Find the designs that keep every fixed condition together, rule the others out with proof, and choose among the rest with the owner.

Use it when
- Several choices depend on each other. One that looks fine alone breaks a rule once it's combined with another.
- One design has to cover many combinations, such as sites, kinds of order and ways in.
- It would be expensive to build a combination that can't work.
- The limits seem to contradict each other, and nobody can say which ones.
- The rules around one shared thing keep changing, and each change touches the others.
- The software itself has to make a plan, such as a roster, a timetable or routes.
- The owner names the method, or the config locks it.

## Don't use it when
- The decision is small and stable, one design is credible, and its guarantee is clear. Write the rule down, put the change behind one guarded operation (it checks the rule as part of the save), and test it. This plain way can keep the same promises.
- You're missing a fact, not a choice. If nobody knows how the store behaves, a small trial tells you more than a longer search.
- A limit comes from a law or a capacity that the team can't judge. Get it settled first by someone who can verify it.
- Nobody will keep the record up to date. With an old assumption, it gives a precise answer to the wrong question.

A large or regulated system makes a mistake more serious. That alone doesn't mean that you need this method.

If the config locks the method, the owner expects three things: the choices and the assumptions in the open, a way to see which hard constraints each design keeps, and an explanation of the result. A table by hand, a solver or a short proof all count. The structure of the system and the way you look for options can vary. If a decision is too small for all this, say so once, with the reason, and let the owner decide.

## Ask first

| Ask the owner | What the answer gives you |
| --- | --- |
| On an ordinary day, what has to work? And what must never happen? | Both sides of each hard constraint. With only the second, a system that refuses everything would pass |
| If you can't have both, which one would you give up, and for what? | What is hard, and what is a preference (a soft constraint). If they would trade it, it's a preference |
| Who may make an exception? | The owner of the constraint. Sometimes that's the customer, for this one order |
| Does it also hold for phone orders, imports and corrections by staff? | The scope. A rule that one way in can skip isn't kept |
| Where does this number come from? Is it a maximum, or does it have to hold most of the time? | A limit that you can calculate with. If nobody knows, write "open", and don't fill it in |
| When something fails, what has to keep working, and how long may the rest be down? | The conditions in which a constraint has to hold. "It has to be available" isn't a limit yet |
| Is any design that keeps all this good enough, or do you want the best one by some measure? | Whether you can stop at the first design that qualifies, or have to compare and rank |
| What has to be decided before you know how the day goes? | Whether one design has to work in every situation, or may change once a fact is known |
| Which of these do you expect to change? | Which assumption to write down, and which second design to keep ready |

Then ask the people who do the work for cases on both sides of each rule. What may follow directly on what? What has to happen after a refusal? Write their answers down before any code exists. They are the expected results of every later check. If those come from running the code, a mistake that the design and the test share stays hidden.

## What it costs

| | This method | The plain way: one guarded operation, reviewed directly |
| --- | --- | --- |
| Upkeep | The record has to move with every changed assumption | Fewer documents. With many ways in and many exceptions, it gets hard to see what has drifted |
| Time | It pays when it stops a combination that can't work. Unclear inputs delay a useful answer | Quick when the guard is familiar. A difficult trade can show up after the build |
| Proof | You can decide cases before there is code. They cover only the choices and inputs on your list | Strong tests on the real store. A failure is harder to explain without the other options beside it |
| Later changes | The written reasons show what a new rule touches | Each change has to explain its new interactions again |
| People | Modeling skill, and time from those who know the work | Less modeling |
| The running system | Nothing, unless you build a solver into it | Nothing |

## How it shapes the parts
- **The reach of a rule sets the smallest commit.** A claim records that something is held, such as a dock from nine to ten. If a rule covers two things, both claims and the record are saved together, or not at all. A part that can't do that is cut too small. A system that runs in several pieces can still keep the rule, if one place makes the commit for its whole reach.
- **One part makes the final decision, and every writer goes through it.** That includes imports, jobs and staff corrections. If several processes write, the rule belongs in the store that they share.
- **What is stored has to show every conflict that the rule names.** A guard can't see what the stored form leaves out.
- **The facts behind a decision change through the same guard.** A changed opening time can break a claim that was already accepted. Decide what happens then. Either the change is held back, or it counts at once: the time closes for new claims, and the old ones are flagged and stay until someone has settled each of them.
- **Views that help people choose are a separate part.** They may lag, because nothing is confirmed from them. Give them their own limit on age, and say what they show when they can't be refreshed.
- **An identity has a reach too.** Dock 1 at two depots is two docks. A van that drives to both is one van. With the wrong reach, the rule refuses what is fine, or misses a real conflict.
- **Privacy shapes the refusal.** If it's private who holds the place, the answer is "no longer available", and nothing more. If every look at private data has to be logged, the log entry comes before the read. Ask the owner what may go on while the log is down.
- **Events come after the commit.** They may refresh a view or tell someone. Writers that confirm first and sort it out later break a rule that has to hold at every moment, unless the right to claim was given out safely before.

## Rules

The developer works with the same ten rules, in the same words.

1. **List each choice with the values it may take, before you judge any of them.** Say which facts are given, such as a budget. If you could change one of them, it's a choice, and it belongs on the list.
2. **Give each constraint a scope, a meaning and an owner before you calculate with it.** A limit that nobody owns stays open.
3. **A hard constraint decides whether a design qualifies. A preference only ranks the designs that qualify.** Never put a penalty on a hard constraint. A good score somewhere else would buy it off.
4. **State what has to succeed, as well as what must never happen.** Name the ordinary conditions with it: the store is up, and nobody else wants the same thing.
5. **Judge complete combinations of choices, under the same conditions.** You may drop a half-finished combination early, but only if every way to finish it breaks a hard constraint.
6. **One allowed case that breaks a hard constraint rules a design out. Passing cases only speak for themselves.** If you claim "always", give an argument that covers every case, and name its assumptions. A case from outside the supported scope doesn't rule a design out. It tells you to look at the scope again.
7. **Enforce a hard constraint where the change becomes final, for every writer.** This is for rules that have to hold at every moment. A view that only helps people choose gets a limit on its age instead.
8. **Say what was held fixed, next to every "impossible" and every "best".** "Impossible with two docks and these start times" is a result. "Impossible" isn't.
9. **Only its owner weakens a constraint. A design that needs a weaker constraint is a proposal.** Show what it gives up, and whose promise it changes.
10. **When an input changes, redo every elimination that rested on it.** A rejected design may be back, and the chosen one may be out.

## Steps
1. Name the decision. Take in only the choices that really depend on each other. Add another one when it starts to touch the same things.
2. List the choices (decision variables), the values each may take (its domain), and the given facts (parameters) with who supplies them.
3. List the constraints. For each one, write the statement, the scope, hard or preference, and the owner.
4. Read them back to the owner, with the cases from the people who do the work. Change the list until it fits.
5. Rule out what can't work. Begin with the smallest real case that a design has to handle. If the design fails it, that case is your counterexample. One case can remove a whole group of designs. Write down the assumption that it rests on.
6. Compare the complete combinations that are left, each with the same cases. Those that keep every hard constraint are feasible. A table is enough while it stays small. Twenty choices with two values each already make a million combinations.
7. Go on with what is left: nothing, several, or too many for a table. See below.
8. Check that the choice holds over time. See below.
9. Ask another agent for a case that breaks the chosen design. Its agreement proves nothing. A case does.
10. Write it into the design, and agree on it with the owner.

**When nothing is left**
- Check the inputs first. If the dock that is marked as taken is really free, there is no conflict.
- Find a small set of constraints that can't hold together (a minimal unsatisfiable subset). Take each one out in turn, and show a case that then works (a witness). If the rest still can't hold together without it, leave it out of the explanation.
- Say what you held fixed while you looked.
- List the repairs, what each one gives up, and whose promise it changes. A third dock and a later start are decisions of different people.
- After a repair, check the whole set again. There can be a second conflict.

**When several are left**
- Drop a design if another one is at least as good on every stated measure, and better on one. This only speaks for the measures on your list. What remains are fair trades (the Pareto frontier).
- Ask which sacrifice is acceptable before you build a score.
- In a strict order (lexicographic), the second measure only decides ties on the first. With weights, first agree what one unit of one measure is worth in the other. When you change a unit, change the weight.
- Show where the answer flips. Suppose one view is up to 60 seconds old and costs 60 calls an hour, and another is up to 20 seconds old and costs 180. If one more call an hour is worth less than a third of a second to the owner, the fresher view wins. If it's worth more, the cheaper one does.
- Keep a design from the middle in the record. It can be a fair trade that no weight ever puts first, and a new hard limit can make it the only one left.
- Write down how much room is left before each limit (slack). A design that sits right on a limit passes, and one retry can break it.
- If the owner can only compare some pairs, show the trades and the points where the answer flips. Don't force a score. If two designs are equal, keep both until the owner agrees on a second measure.

**When there are too many for a table**
- Let one choice narrow the next (propagation). Remove a value that no value of a neighbor can go with. Then look at the neighbors again, because each removal can cause another.
- Fitting in pairs isn't enough. Three loadings start at nine, and there are two docks. Every pair fits, and the three together don't. Check a rule about a group for the whole group.
- What you removed inside one branch comes back when you leave that branch (backtracking).
- Skip a branch only if nothing in it can give what you were asked for. If you need every tie, or a second measure decides between ties, a branch that can only equal the best so far still counts. If you were asked for every design that qualifies, a bad score closes no branch.
- An early cut is only as good as its estimate. If you assume that every design needs two calls, you throw away the one that gets by with a single call.
- A loosened model can rule things out, and nothing more. If even that has no answer, the strict one has none. If it has an answer, that isn't a design yet. Nobody can build half a dock.
- Treat two options as the same only if swapping them changes nothing: not what is free, what fits, where it is, or any score.
- Keep the exact model, the inputs, the goal, the reason why the search stopped, and what it found.

| How the search ended | What you know | What to do |
| --- | --- | --- |
| Proven best | Nothing that the model allows ranks higher | Check the tolerance and the rounding, then the assumptions |
| A design that works, not proven best | It works. A better one may exist | Say how much better one could still be |
| Proven impossible | Nothing works with these fixed facts | Explain the conflict. More searching won't help |
| Stopped with nothing found | Nothing | Say that it's open. That isn't "impossible" |
| The model was rejected | The question was never asked | Correct the model |

**When it has to hold over time**
- Decide whether one design has to work in every situation (robust), or may change once a fact is known (contingent). Two designs that each work in one situation aren't one design that works in both.
- If it may change, say what notices the situation, how the switch goes, and what happens if both situations come together.
- For a limit on time or age, say from which moment to which moment you measure, and whether it's a maximum or a share of the cases.
- A calculated worst case above the limit leaves the question open. One real case above it proves a miss.

## When the software itself makes the plan

This is for a roster, a timetable, routes, or who gets which room. In the rest of this skill, you choose a design once. Here, the software chooses a plan every time it runs. A must is a hard constraint, and a wish is a preference.

Settle this before anybody picks a tool:

| Ask the owner | What the answer gives you |
| --- | --- |
| "Nobody works two shifts at once" is a must. "Kim would like Fridays off" is a wish. What is each of the others? | Both lists. A wish that counts as a must ends in "no plan", and nobody can say why |
| Who may trade one wish for another, and who may loosen a must? | Whose yes a repair needs. The software only proposes it |
| Two plans keep every must. Which one is better? | What "best" means: one measure after the other, or weights that the owner has agreed to |
| How long may it search, and what do people see then? | When it stops, and the words for a plan that works and isn't proven best |
| What do people hear when nothing fits? | Which musts can't hold together, and who may loosen each one |

The developer has these rules in the same words:

- **Drop every plan that breaks a must, and rank only the rest by the wishes.** In one score, enough wishes would buy off a must.
- **Say how the search ended.** The best plan after ten seconds isn't the best there is, and "nothing found" isn't "impossible".
- **When nothing fits, name the musts that can't hold together.** "No solution" tells nobody what to change.
- **Check every must again when the plan is saved.** The facts may have changed while it was being made.

In the design, write the musts with their owners, the wishes in their order, the longest search, and the words for each way that a search can end. A change that somebody makes to the plan by hand goes through the same check.

## What to write in the design

In the HLD, or in the SDD if it's about one part:

| Part | What to write |
| --- | --- |
| The promise | What succeeds in ordinary conditions, and what never happens, with the cases on both sides. Their expected results stand beside the checks, in `tests_components_design.md` |
| The choices | Each choice with its values, and the given facts with who supplies them |
| The constraints | Statement, scope, hard or preference, owner |
| Ruled out | Each group of designs, and the case that broke it |
| Chosen | The complete combination, and why it was preferred |
| Also qualifies | The other designs that keep every hard constraint, and when to look at them again |
| Shown so far | What was argued for every case, what was only tried, and what has to be shown on the running system |
| Reopen when | The changes that would bring a rejected design back, or put the chosen one in doubt |

In the design entry, only what must stay true:
- the hard constraints that this part keeps, with both sides
- that every writer goes through this part
- the assumptions that it rests on
- where the cases and the choices are, in the line "Details", because the developer builds from them
- the name of the method. The project manager copies it to the design ticket, and that opens the versions of the other roles

When you change an agreed design, add:
- the promise before and after, and the alternatives that also keep it
- the parts that it touches, and what happens to existing records
- how every writer gets to the new rule before it applies
- the way back. Before the new rule applies, you simply don't switch it on. Afterward, stop new cases, keep the new check and the records that exist, and settle those before you return to the old rule

## What to look for in a plan
- Can the stored form show every conflict? Try two loadings that overlap and start at different times.
- Where is the final check, and does the plan list every writer that goes through it? Judge it by what happens in a conflict, not by where the check is written. A store that refuses the second writer counts, even if a screen checks too.
- Does a move keep the old claim until the new one is final?
- What happens when the reply is lost and the request comes again?
- Is there a test in which an ordinary request succeeds?
- Where do the expected results come from: the people who know the work, or the code?
- Does the plan add a limit that isn't in the design, or turn a preference into a block?
- Do imports and settings stay inside the assumptions?
- What does a refusal give away?

When a developer says that the design doesn't fit, look at what they bring:

| What the developer brings | What it proves | What happens next |
| --- | --- | --- |
| An allowed case that breaks a hard constraint | The design is out | Take the next design that qualified, or compare again |
| A case from outside the supported scope | Nothing about the design yet | The owner decides whether the scope grows |
| An assumption that doesn't hold, such as an import with other values | Every elimination that rested on it is open | Stop the value at the way in, or redo the eliminations |
| Constraints that can't hold together, with a working case for each one that is taken out | The conflict is real, with these fixed facts | Each repair goes to the owner of its constraint |
| A calculated worst case above a limit | It's open | Calculate more tightly, or measure |
| A real run above the limit | The limit is missed | Change the design, or ask the owner about the limit |

If the design stands, answer with the constraint and the case that rule out what the developer proposes. If you can't name one, their proposal is still open.

## Watch for
- A score that is worked out before the hard constraints are checked.
- A limit that you filled in because the calculation needed a number.
- A preference that became a filter. It takes a choice away from the person who had it.
- "It qualifies", said about the whole system, when only one rule was compared.
- "Impossible" after looking at some of the designs. It takes all of them, checked or ruled out for a sound reason.
- A rule that nobody wrote down. The model still runs, and answers another question.
- A cost that hides a broken promise. Say whose promise changes.
- Two agents or two tools that agree. If they share an assumption that nobody checked, that isn't a second opinion.
- A solver in the code, or a field that is called "constraint". Neither shows that a design was found this way. Look for an option that a stated condition ruled out, a case that shows that the chosen design works, and a way to repeat the reasoning.

## Example

A parcel depot has a few docks. A loading needs a van and a dock for its whole time. Planners use a screen, and partners send their loadings as an import.

- **Hard:** a van and a dock never have two loadings at the same moment. An ordinary request for a free van and a free dock succeeds. A refused move keeps the old time.
- **Preference:** the design that is easiest to explain and check.
- **Choices:** what a claim is, and which view of the docks counts.

| What a claim is | The view that the planner saw counts | It's checked again as part of the save |
| --- | --- | --- |
| Its start | Out | Out. A loading from 9:00 to 9:30 and one from 9:15 have different starts, and they overlap |
| Every quarter hour that it covers | Out | Qualifies. Loadings that overlap share a quarter hour, as long as every start is on the quarter hour |
| Its exact start and end | Out | Qualifies, as long as two saves at the same moment can't both pass the check. Two loadings overlap if each starts before the other ends |

One case rules out the whole first column: two planners see the same free dock, and both save.

Two designs are left. Every start is on the quarter hour today, and "one claim for each van or dock and quarter hour" is easy to check. So the owner agrees to quarter hours. That's a preference, and the record says so. Exact times stay in the record as the design to go back to. The record also says what reopens it: a start at 9:10. A loading from 9:00 to 9:30 claims 9:00 and 9:15. One from 9:10 to 9:25 claims 9:10. They overlap, and they share nothing.

Then a second depot opens, and a van needs 15 minutes between the two. The promise has changed, so the eliminations are done again. A separate list of claims for each depot is out, because a van could be booked at both. Keeping 15 minutes free after every loading is out too, because it refuses two loadings in a row at one depot. What qualifies is one check across both depots, in the same save, against the loading before and the loading after.

## Done when
- Every choice has its values. Every constraint has a scope, an owner, and "hard" or "preference".
- Every rejected design has a case or an argument against it.
- The chosen design has a case in which an ordinary request succeeds.
- Every "impossible" and "best" names what was held fixed.
- Limits that nobody could settle are written down as open.
- The owner has agreed to the choice, and to what it gives up.
- The record says what would reopen it.

## Then open
- `cache/risk/which_one_fits_how_much_design.md` when you aren't sure that the decision needs this much.
- `cache/risk/attribute_driven.md` when several quality goals have to hold together, and their limits still have to be worked out.
- `cache/risk/risk_driven.md` when one unknown could rule out the whole design.
- `cache/risk/formal_specification.md` when you have to show that no order of events breaks the chosen design.
- `cache/domain/domain_driven.md` when the words for the rules, or the border around them, aren't clear.
- `subjects/rules_that_must_never_break.md` for the plain way: one guarded operation that every writer goes through.
- `subjects/goals_that_can_be_checked.md` when a limit has no measure yet.
- `subjects/record_a_decision.md` when you write the choice down.
