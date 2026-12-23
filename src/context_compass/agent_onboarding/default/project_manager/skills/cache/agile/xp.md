# Extreme Programming (XP): planning version

Purpose
- Helps you run the work in short loops: the owner picks stories every week, and every change is checked while it's still cheap to fix.

Use it when
- Needs, rules and design keep changing together, and mistakes turn up when they're already expensive
- `dev_cycle` names XP, or the owner asks for it by name
- The owner can settle an example before the code depends on it
- Changes pass alone and fail together, again and again

## Don't use it when

- **The change is small and familiar, and a quick review finds the mistakes.** One developer, a quick, focused review and the same shared checks do the same for less.
- **Nobody can settle the scope.** While everyone waits for a group to agree, more tests only protect a reading that nobody chose. Arrange the decision first, or build only the part that's decided.
- **The answer that matters comes from outside,** such as a supplier, a rare device or one fixed changeover. A four-day wait stays four days. Book that check early, and use cheap tests for what they can show.
- **A contract fixes the scope, and every change needs a formal review.** Let the plan with gates lead, and use XP's engineering practices between the gates.
- **Most of the work is quick fixes under stable rules.** Use Kanban, and keep the failing test first and the joined checks.
- **The code is old, and its tests can't be trusted.** Start with one place where it can be tested, and with a qualified review. The whole method can wait.
- **Only one thing keeps going wrong.** Add the one practice that answers it.

When `dev_cycle` is `locked` to XP and one of these is true, say so once, with the reason. The owner decides.

## Ask first

| Question for the owner | What the answer decides |
| --- | --- |
| Which XP do you mean? | Early XP: two people write all production code together, a customer works with the team full time, the code belongs to everyone, and joined checks run often. Later XP: five values, a set of principles, and practices that a team tries, watches and adjusts. Write down which one, and agree on every adaptation |
| Who decides the scope, and who knows the daily work? | Who can settle an example, and who can explain one. Often these are two people |
| How long did the last disputed example take to settle? | If it took longer than the work, fix that first, or pick smaller stories |
| When are you there each week? | The week needs a time to choose, a time to settle what comes up, and a time to try the result |
| Where should this be in a few months? | The direction that the weekly choices follow |
| Which promises and checks can never be cut, and which need an independent person? | What stays when time runs short, and whose time to book |
| When do changes reach users, and who decides that? | The release. Joining the work daily and releasing weekly go together well |

If the owner means early XP, its own list is: planning game, small releases, metaphor (one shared picture of the system), simple design, tests, refactoring, pair programming, continuous integration, collective ownership, on-site customer, 40-hour weeks, open workspace, and just rules (the team may change a rule when it agrees on how to judge the effect). With agents as developers this can't be done to the letter, because its pairs are people. Say so, and agree on what takes their place.

XP designs for the stories of today. If `required_before_code` is `whole`, the two pull against each other. Say that too, and let the owner decide. The same goes for `construction` when it doesn't allow `test_driven`, because XP rests on the failing test first.

Find out yourself: follow the last change from its first example to its release. Where did it wait? Which mistake came out late, and which check could have shown it earlier?

## The rules that make it what it is

The practices hold each other up. Take one away, and the others lose their point:

- Without quick tests, the owner learns what to change, and every change puts old behavior at risk.
- Without the owner, good tests protect a reading that nobody chose.
- Without frequent joining, every change is right about itself and wrong about everyone else's latest code.
- Without early use, there's a usable version, and nobody learns anything from it.

So when you leave one out, say what does its job instead.

1. **The owner decides value, order and scope. The developers estimate, and say what is unsafe or too costly.** That makes a change of plan a choice, not a surprise.
2. **Stories.** A story is a usable outcome that's small enough to discuss, estimate and check. "A customer can move a delivery to another day" is a story. "The new table is in the database" is a task inside it, and gives the owner nothing to judge.
3. **Examples before code.** Each story has examples of what should happen and what should be refused. The expected result comes from the owner's example, never from the code, because a test that copies the code agrees with its mistakes.
4. **Weekly Cycle and Slack.** Every week the owner picks stories, knowing their cost. Something in the week is optional, so that there's a real choice when the work grows.
5. **Quarterly Cycle.** One direction for the next months guides the weekly choices.
6. **When time runs short, cut scope.** The refusals, the safety rules and the joined checks belong to the smallest story too. Without them it's only small because its quality was cut.
7. **Test-First Programming.** A test for the next behavior fails first, for the intended reason. The smallest change makes it pass. Then the code is tidied up while the same tests keep passing.
8. **Continuous Integration and the Ten-Minute Build.** Small changes join the shared version every few hours, at least daily. What gets checked is the joined version, because two changes can each pass alone and fail together. Name the exact version that was checked. In one shared folder, someone else's unfinished change can be part of the run. Repair a broken version before anything new joins it.
9. **Small releases.** Each release gives real users one whole, useful result, with everything that protects them. How often that happens is a business decision. A green build only makes it possible.
10. **Incremental Design.** Design for today's stories. Let the design grow, and write down why. If a story changes a promise, that decision comes before the code.
11. **Shared ownership.** Any developer may improve any part, with one way of naming and writing things. Business choices stay with the owner, and a required outside check stays required.

The five values (communication, simplicity, feedback, courage, respect) say what a practice is for. When a practice stops doing its job, change the practice and keep what it protected.

Some practices were made for people in one room. This is what the team does instead:

| Practice | What this team does |
| --- | --- |
| Sit Together | A question reaches whoever can answer it while the choice is still open. The answer goes on the ticket, because the conversation won't last |
| Whole Team | The owner decides, someone who does the daily work shows how it really goes, and the roles build and check. If the owner has little time, book it before you fill the week |
| Informative Workspace | One place shows this week's result, the rule that everyone relies on, the newest check and its version, the next step, and what gets dropped first when time runs short |
| Energized Work | It protects attention. Plan no more than the people who decide and check can really look at |
| Pair Programming | Two agents with the same instructions can repeat the same mistake. So one writes the change. The other gets only the rule and the examples, looks for a case that breaks the rule, and sees the code afterward. It's an adaptation, so say that. Where two people or an independent reviewer are needed, find them |
| Rotating pairs | An agent forgets what it learned. Put the reason into the design and the rule into a test, in the same words. Check it: a fresh agent can predict a changed case from those alone |

## How to run it with this team

**Plan: choose the week.**

1. Write the direction for the next months in one sentence.
2. Ask the developers to estimate each story. The estimate covers the code, the tests, the joined check, corrections and the owner's look.
3. Set the budget from what was really finished last week, minus support and other work. Count the hours of whoever checks, corrects and joins. An agent drafts in minutes, and checking the draft can still fill an afternoon.
4. The owner puts the stories in order. Take the first. Add a second if it fits, then something optional. Leave some hours free.
5. Agree now what gets dropped first when the work grows.
6. Fit the rhythm to the owner's time, not to the speed of the agents. More agents don't give the owner another morning.

For example, a parcel service has 13 hours for checking, correcting and joining this week.

| Story | Hours | The owner's choice |
| --- | --- | --- |
| A customer can move a delivery to another day | 8 | First |
| The driver's list marks the moved parcels | 3 | Second |
| A clearer text in the confirmation | 1 | Optional, gets dropped first |
| Nothing planned | 1 | Margin |

In the middle of the week, 5 hours are spent. The first joined check shows that the route planner still uses the old day. The developer needs 6 more hours, and 8 are left. The story and the driver's list would take 9. The owner keeps the story, and puts the other two back on the list. That leaves 2 hours for surprises. The first estimate minus the hours spent would have said that 3 hours of work remain, and that was wrong.

**Get ready: turn a story into a ticket.**

1. Write down who can do what, what stays as it is, and what is left for later.
2. Cut through everything that the outcome needs, from the screen to the saved result. One layer alone gives the owner nothing to try.
3. Have the architect collect the examples with the owner, with made-up data:
   - the ordinary case, and what gets saved
   - a refusal, and what stays untouched after it
   - the exact boundary, from both sides
   - two requests for the same thing at the same moment. Two in a row don't show this
   - every other way in that has to keep the same rule
4. When a word has two readings, the architect puts one example of each side by side, and lets the owner pick. The answer goes on the ticket.
5. Check the design. If the story changes a promise, the architect and the owner decide that first: the old promise, the new one, the reason, the other option, what it touches, and the way back.
6. Leave the tasks to the developer. They stay on the story's ticket, with every small change that belongs to it.

**Look: keep the loops short.**

1. Bring the shared view of the week up to date: the newest check with its version, the next step, and who takes it.
2. Get the first joined check early in the week, through the path that real users take. That's where estimates break.
3. Limit the open code changes by what can be checked. Start with one, and count waiting and returned ones. Allow two when small, independent changes keep reaching a checked result without a queue. Go back to one when results wait, or when checks get skipped.
4. Give the other agents questions that don't edit the code: who relies on this rule, which case breaks it, does the joined version pass? Each one needs the story, the promise, the expected behavior and the exact version. The developer of the open change decides what the answer means for it.
5. Measure the delay until someone acts on a result. A change waits 40 minutes before it joins, the run waits 15, the build takes 6, and nobody reads the result for 20. That's 81 minutes, and a faster build saves almost none of it.
6. Keep the quick build trustworthy. Slower checks, such as many phones or real load, run less often. Say which decision needs their result.

**Replan: when the work grows or breaks.**

1. Ask what is left to do now. The estimate minus the hours spent is wrong as soon as something new turns up.
2. Show the owner the hours left, what each story still needs, and what can move. The owner drops or defers a separate story. A smaller story that's right by itself is a fair offer. A story with a known fault on another path isn't the agreed one.
3. Sort what turned up:

| What it is | What to do |
| --- | --- |
| A defect: an agreed example fails | Fix it inside the story |
| A new wish | Estimate it, and let the owner order it like any other |
| A rule that can be read in two ways | The architect lets the owner pick between two examples, and the answer goes on the ticket |

4. Never change an expected result because the code already does something else. That throws the agreement away.
5. When the shared version breaks, show it, and let nothing new join. If the cause is clear, repair it. If it isn't, go back to the last good version, and look for the cause there. Then repeat the example that failed, its neighbors, the old paths and the access checks on the exact version that's shared. Other work can go on from the last good version.
6. When something urgent interrupts, or a conversation gets too long, keep the open change, the last good version and what the failed check showed. The replacement reads the story, the joined result, the open example and the next decision before it does anything again.
7. When the owner's answers take longer than the work, fix that, or pick smaller stories. Faster code leaves that delay where it is.

**Close: accept, release and learn.** One of these never proves the next:

| Moment | What shows it | What it allows |
| --- | --- | --- |
| Joined | The shared version passes the story's examples | The owner can try it, and others can build on it |
| Accepted | The owner, or someone who does the daily work, gets the result without help | The story counts, and can be released |
| Released | The person who decides on releases said yes, old and new records both work, and there's a way back | It goes live |
| In use | The intended people have it, and someone saw it work | More users, or the next step |
| Helpful | Similar cases before and after, over a fair time | The next stories |

If the joined code or a setting changes after the owner accepted it, repeat what depended on it. Going back to an older version doesn't undo a sent message or a confirmed order. When parts go live at different times, old and new versions meet for a while. Check those pairs too, and agree on the order.

Then look at the practices themselves:

1. Ask which loop caught the last mistake, and which one should have.
2. Keep a practice when it keeps catching things early, or when more than one agent or person can now change that part safely.
3. Narrow it when it mostly adds waiting, and a quick review finds the same things in time.
4. Try a new one on one kind of story for a month. Follow every chosen story for the same number of days, and count the unfinished ones. Compare the time until a wrong rule is found, the hours with corrections, and the wait until the joined check. A better number that comes from a dropped check is no improvement.

**Together with another cycle.** XP says how to build and check. Another cycle can say what comes next:

- **Scrum:** use the practices inside the Sprint, and put the checks into the Definition of Done. XP's weekly talk isn't Sprint Planning, and a change of scope has to respect the Sprint Goal.
- **Kanban:** stories come in one at a time, when there's room. The examples and checks stay the same. Someone still has to decide what is worth doing.
- **Shape Up:** choosing the work again every week breaks the protection that a bet gives. Change details and optional parts inside the bet. Reopen the bet only when new facts break its basis.
- **A plan with gates:** build and check small pieces inside a stage, and keep the evidence for the gate current. Saving all tests for a later stage breaks XP. Waiting for a required outside approval doesn't.

## What changes for the other roles

Name `xp` on every design ticket, and `test_driven` as what the part uses. That opens the other roles' version of both skills.

- **Owner.** Picks stories every week, knowing their cost. Settles examples, and tries the result.
- **Architect.** Design for today's stories. Let the design grow, and write down why.
- **Developer.** Leads on the practices: failing test, smallest change, tidy up, join the work often.
- **Design engineer.** Expect many small updates. Tidying can change the docs, never a promise.

## Watch for

| What you see | What is missing | What to change first |
| --- | --- | --- |
| A week of "database finished" and "screen finished" | A result that the owner can try | Cut the next story by what someone can do with it |
| Tests that only check that a function was called | The effect. A refusal could still leave a record behind | Test the expected answer and the expected saved state |
| A second agent agrees with whatever the first one wrote | An independent view | Give it the rule and the examples first, and the code last |
| Old branches are green, and the shared version is often red | A current joined check, and someone who repairs it | Make the next change smaller, and restore a good shared version |
| Only one conversation knows why a rule is the way it is | Knowledge that outlives it | Write the reason into the design, and let a fresh agent explain a changed case |
| The first scope is still promised after the estimate grew | The owner's choice | Show the hours left, and ask which story moves |
| Refusals and edge cases are left out to make the week | Quality that was cut without a word | Make the scope or the audience smaller, and keep the checks |
| A check is repeated until it's green | An explanation | Reproduce the failure, and find its cause |
| Generated changes are counted as finished stories | An accepted result | Count the stories that the owner accepted on the joined version |

## Done when

- The owner picked this week's stories, knowing their cost, and knows what gets dropped first
- Every story in work has examples with expected results from the owner, refusals and boundaries included
- You can name the last joined version that passed, and what is still open on it
- Accepted, released and seen in use are recorded apart
- Every practice that's left out or adapted is written down with what does its job, and the owner agreed
- You can name a decision that one of the loops changed. When none ever does, the loops cost more than they give

## Then open

- `cache/agile/which_one_fits_choosing_xp_practices.md`: when only some of the practices are wanted
- `cache/construction/test_driven.md`: when the failing test first has to be planned or judged
- `cache/practices/ci_cd.md` and `cache/practices/trunk_based.md`: when joining the work is the weak spot
- `subjects/cut_and_order_the_work.md`: when a story is too big to check
- `subjects/forecasts_and_promises.md`: when someone needs a date
- `cache/agile/scrum.md`, `cache/agile/kanban.md` or `cache/agile/shape_up.md`: when another cycle says what comes next
- `cache/practices/which_one_fits_release_frequency_and_control.md`: when accepted work waits for its release
