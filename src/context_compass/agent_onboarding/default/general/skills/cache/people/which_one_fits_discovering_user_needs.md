# Which one fits: How should a team find out what users need?

Purpose
- Pick the right first move when the team has to learn something about users before it changes a screen or a service.

Use it when
- The team has to learn something about users before it can decide what to build, and it isn't clear how to find out
- People give up on a task, take routes that nobody planned, or keep asking staff for help
- Nobody has settled what a person gets after a refusal, a conflict or a lost answer
- Two people read the same rule differently
- The `people` setting is `open` or `choose`, and the owner wants to see the options

The options
- **A short requirement with focused checks** (the plain way). Keep the change and the few examples that matter in one place, and check the real outcome.
- **User-centered design.** Watch people do the task with their own tools, in their own surroundings. Then try candidate designs with them.
- **Use-case-driven design.** Start from the goal of an actor, which is a person in a role or an outside system. Write the main success path and its extensions, the paths that end differently or recover. Trace them to the parts that deliver them.
- **Behavior-driven development (BDD).** Bring the people who know the work together. Agree on the behavior through contrasting examples, write them as scenarios, and automate the checks that are worth repeating.

Ask first

Look at the `people` setting. With `locked`, use what is on the list and skip this choice. If it fits badly, say so once, with the reason, and the owner decides. With `choose`, compare only the names on the list, with the plain way beside them. With `none`, take the plain way.

Then find out what is unknown. That decides the first move:

| What nobody knows yet | First move |
| --- | --- |
| What people are trying to do, or what stops them | User-centered design |
| How they get to a known goal, above all after a refusal, a conflict or a lost answer | Use-case-driven design |
| What should happen in one particular situation, on a path that everyone agrees on | BDD |
| Nothing. The users, the goal, the route and the rule are known, and you can show how you know | The plain way |

One piece of work can need all three answers. Start with the one that could change what you build.

If the unknown isn't clear, pick the two or three questions below whose answers could change your next step. Ask about the last attempt, and about what the person did next. What people do when the screen isn't there often tells you more than their description of the screen.

1. **"The last time someone did this, what were they trying to get done? Where did they stop, switch to another channel or ask for help?"**
   - They wanted something else, or used a route, a device or an access method that nobody planned for: user-centered design. Make a prototype only after you can state the need without naming a button or a page.
   - They understood the task, and the service lost track of the result: use cases. Follow the handoff, and ask who has the information to settle it.
2. **"Which devices, connections and access methods do people really use, and where do they get stuck?"**
   - The team has only seen it work on its own setup: user-centered design, with people on their usual phone, keyboard or assistive technology.
   - Earlier observation already covers these people and conditions, and the change is narrow: the plain way.
3. **"When the answer gets lost, what does the person have to find out, and what may staff tell them?"**
   - Nobody can say what became of the request: use cases, with an ending for done, for refused and for not known yet. If a proven way to find out exists, reuse it.
   - The service knows, but people can't tell which of two answers counts: user-centered design.
4. **"Here are two cases that differ in one fact. Should they end the same way, and who can decide that?"**
   - Sensible people give different answers: BDD. Get the decision from the person who owns the rule before anyone writes down the expected result.
   - The rule is decided, and it's tested where it takes effect: the plain way. Keep that test.
5. **"Who has to finish or recover alone, and where is help from staff a normal way to finish?"**
   - Alone: user-centered design. Watch the task under those conditions, and record what people do before anyone helps.
   - Help is normal: use cases. Give the assisted route its hours, what staff may see, and how they establish the result. Then watch that route too.
6. **"Who would have to take part to settle this?"**
   - Only a user can show it, by trying: a small session with users comes first.
   - Staff can decide the outcome, but nobody knows whether the system delivers it: agree on the case with them, then check the effect. If the rule changes several endings, use a use case and BDD together.

Where each one works best

**A short requirement with focused checks**
- Best when earlier evidence covers the users, the workflow and the promise, and the change alters one narrow, stable detail. One table with an allowed action and a refused action can be stronger than a long document that only covers success.
- Not when you can't show why the old assumptions still hold. A second site, a new group or another device can create a new need behind a screen that looks the same. A check of the changed field won't notice that.

**User-centered design**
- Best when people do things that the team can't explain, work under interruption, or meet different barriers because they have different access needs. The first action that someone relies on, before any help, is better evidence than their opinion of the screen. Look for the people whose situation could change the answer.
- Not when people read the answer correctly and the service can't establish it. Sessions will show the frustration and leave the cause alone. A prototype can even show a clear answer that the running service could never give.
- Not when earlier observation covers the same situation, and the change repairs a known fault in a rule. Trace the fault and check the repair first.

**Use-case-driven design**
- Best when people agree on the goal and can read the controls, but the request crosses people or systems. Its minimum guarantee says what stays true on every ending, so it holds for the website, the help desk and the decision that arrives late. It also shows which operation to build first.
- Not when the steps would be guesses. You get an exact description of work that nobody does.
- Not when the goal and all the endings that matter already fit in one agreed table. More branching text is a second copy to keep up to date.
- What it leaves open: whether a screen makes its endings clear to people.

**BDD**
- Best when the goal and the route are understood, and a small difference turns the right result around. Compare cases that change one relevant condition. Automate them when the team can set up the conditions and see the real effect.
- Not when the rule is settled, and a direct test already catches the wrong result. Another wording of the same decision buys little.
- What it leaves open: everything the people in the room didn't think to ask. A suite can pass while a goal is missing, or while a stand-in never checks that the real record changed.

**One complaint, four first moves.** Customers tell a shop: "I changed my order and got the wrong thing."
- The order was right all along. People took a change that they had only looked at for a change that they had made: user-centered design.
- After a dropped connection, neither the customer nor the help desk can find out whether the change went through: use cases.
- Two people in the shop disagree about whether an order can still change once it's packed: BDD.
- The page only needs a clearer label, and it does the same as before: the plain way. If people then read the new label as a promise, it's a question for users again.

**When only part of the picture is visible**
- Several teams or suppliers each see one part of the task. If the whole path is missing, write one shared use case. If a rule is missing, do BDD together. If nobody knows what happens between the systems in practice, do research with users. In all three, name an owner for the boundary and share the examples.
- Privacy limits what you can watch, or an access route is hard to set up. Treat what you haven't covered as open. Use written paths and examples for what they can answer, and arrange to observe the gap that matters.

**What doesn't decide it.** The size of the team and the pace of change set the amount of work, not the method. One team can do with a short session, a flow on one page and two examples. Many channels, frequent rule changes or serious consequences make it worth keeping the evidence up to date. Heavy traffic alone points to nothing.

What each one costs

| | Plain way | User-centered design | Use cases | BDD |
| --- | --- | --- | --- | --- |
| What you pay first | Almost nothing | Finding people, accessible sessions, time to make sense of what you saw | People have to agree on the boundary and the endings | The time of the people who know the work |
| What you pay later | Little, while the work is stable. Missing a group or a recovery path costs more later | Findings age when people or tools change | The text and the code drift apart unless someone keeps them together | Stable test data and upkeep. Scenarios tied to screen steps, or copies of one rule, are expensive to change |
| When the first result comes | As soon as the check passes, if the scope is really understood | A small prototype can stop a bad idea before it's built. Feedback takes time to arrange | A few complete paths at a time. Writing every future path first delays useful work | One example can settle a rule before the code. For a settled small change, workshops and tools only add delay |
| What it proves | The same result as a bigger method, if you really knew the rest | Whether people get there and understand it. It doesn't exercise every state of the service | Which paths need a check. It doesn't show that they work | The agreed results, under the conditions that ran |
| What it shows about speed and waiting | The part you touched. A faster step can move the wait to somebody else | Waiting, repeated work and calls for help, as people live them. A prototype can behave differently from the real system | A time limit for the whole task, recovery included | Chosen failures and recoveries. It says nothing about capacity |
| Growth | Fits many unrelated, stable changes. A pile of narrow requirements can hide a shared goal | Shows work that moves to the staff. A new group or site needs new evidence | Shows which roles and paths multiply with each channel | One rule can serve many channels. Each channel still has to prove that it reaches the rule |
| Security and privacy | Check the scope before you assume that the old permissions still cover it | Shows what leaks in a handoff. The research needs protected access itself | Says who may see what after success, refusal and recovery | Can prove that a refused request changed nothing. Use safe test data |

What combines, and what clashes
- **Pick one** for one understood rule in a service that you know. Use-case extensions and BDD examples settle the same thing there. A short table with a focused check does it too, if it shows the same differences.
- **Combine them** when each one answers a question that the other leaves open. User-centered design finds that people take a proposed change for a finished one. A use case sets out how they check what holds now. BDD keeps "proposed" and "done" apart in agreed checks.
- **One needs the other first.** A repeatable check needs an agreed result and a reliable way to see it. The agreement can come from an example, a use case or a plain decision. In the same way, someone who succeeds alone with a prototype only proves something if the real service could give that answer. What the simulation assumes is part of the evidence.
- **One session can serve several.** Ask what a walkthrough really did: discover the need, settle what the service owes, watch someone act, or check the real outcome. Record the evidence for each one. A use-case walkthrough where users act without help is as good as a separate usability test under the same conditions.
- **Coaching clashes with proof.** Leading someone to the approved answer helps to sharpen an example. After that, the session can't show that they would manage alone. Record what they do, and how they read it, before anyone helps.
- **Examples that list clicks clash with design.** They limit what a designer can still change. Write the outcome that's needed, and name a control only when the control is part of the promise.

What would change the answer

| From | To | When |
| --- | --- | --- |
| User-centered design | Use cases | People can read the result, but the service can't establish what happened after a handoff or a lost answer. Settle the recovery path first. Then test again whether people understand it |
| Use cases | User-centered design | Every path is agreed and works, and the people it's for still can't finish or understand one without help. A second site, a new language or another device can cause this, even when the contract hasn't changed |
| Use cases or the plain way | BDD | Two starting points that look alike should end differently, the people who own the rule disagree, and the rule has to survive later changes. Agree on both results, and on what the system does when it lacks the fact that tells them apart |
| BDD | The plain way | Everyone shares the rule and the way to see its effect, the change is one narrow detail, and an existing check would catch the same mistake. Keep that check. Come back when a new actor or policy brings a new disagreement |

Also look again when the goal changes who has to manage alone. If staff may help, judge the time, the permission and the result of that route as part of the job. If people have to manage alone, a result with coaching doesn't fill the gap.

Then open
- User-centered design: `cache/people/user_centered.md`. It has no coding version. A developer finds what the code has to do in the design entry.
- Use-case-driven design: `cache/people/use_case_driven.md`
- BDD: `cache/people/behavior_driven.md`
- The plain way: `subjects/testing.md` for the rule, its examples and the check, and `subjects/goals_that_can_be_checked.md` when the requirement needs a number
