# Which one fits: how far should a change reach?

Purpose
- Put the change where the failure begins, and make it no wider than the promise needs

Use it when
- Something has failed, the cause is shown, and you plan what to change
- "That's the third time. Do we fix it again, or is the design wrong?"
- The same repair is needed in one place after the other
- Somebody wants to split a part off, or design it again, because something failed

The options
- **A focused change where the duty already lies.** This is the plain way. Settle what a word means, repair a mechanism, or free the step where finished work waits. The boundaries stay as they are.
- **A change to a promise or a boundary that several parts share.** Change what was promised, give a shared decision one owner, or give a part its own recovery or its own release.

Give the focused change its strongest version before you compare. Both options have to keep the same promise, under the same load and the same failure, with the same people to look after them.

The developer shows where it goes wrong first. The architect says what the design promised. When a promise changes, the owner decides.

Ask first

**1. Is the cause shown?** If it isn't, neither option fits yet. Three failures in one part can have three causes. Find it first, and write down the safe way until then, who looks, and on which day. While it does harm, stop the harm before anything else.

**2. Where does it go wrong first?** Follow one real case from what was owed to what the person saw. The change belongs at the first step that is wrong or missing. In this example, customers of a parcel service didn't get a parcel that was waiting for them:

| What you find | It begins in | How far the change reaches |
| --- | --- | --- |
| The message said "processed", and people didn't know that they could come | The meaning | Focused: agree on the word with the people who read it. Shared, when several parts use the word in different ways |
| The parcel was saved. A restart came before the message was saved | A mechanism | Focused: the part that saves the parcel saves the message with it. A better retry later on can't help |
| Two counters gave the same locker to two parcels | The boundary | Shared: one part decides on lockers, and every writer goes through it. Focused, when the design has that guard already and one way in goes around it |
| The repair was finished, and waited for nine days | The release | Focused: the step where it waited, such as one busy reviewer. Shared, when it keeps waiting for other parts that have to go out with it |
| No message went out for a day, and a customer noticed first | The running | Focused: a check that starts from what was owed. It needs a design change when it adds a promise or gives somebody a new duty |

**3. What did the design promise, in the version that was live?**
- It promises this, and the code doesn't do it: a defect. The change is focused, however serious the failure was.
- It can't keep its own promise, or never thought of this: a design change. It's the shared kind when other parts count on that promise.
- The documents disagree: the architect finds out, and the owner says what was meant.

**4. Can the part with the duty decide alone, with the facts that it has?**
- Yes: focused.
- No, because others decide the same thing: shared. Give the whole decision to one of them.
- No, because a supplier can't say what became of a request: neither option creates that answer. Agree on what happens then, such as holding it, another way or another supplier.

**5. What does the person have to know at once, and what can come later?** What they need at once stays with the part that decides it. What can come later may move to another part. Then agree on what they see until it's done.

**6. Was a good repair live in that place, and did it meet the same case again?**
- No: finish that one first. A repair that was never live has shown nothing.
- It held there, and the next caller has the same fault: shared. The rule needs one home.
- It failed in the same way: the failure begins somewhere else. Go back to question 2. When something shared keeps bringing it back, the change is shared too.

**7. What has the owner fixed, and for how much?** A locked method, a limit or an approval counts for the scope that they named. When an option breaks it, show the owner the conflict, what the smallest allowed option can do, and which exception the other one needs.

**8. Who can see it, stop it and repair it in the hours that count?** Name a person, because an agent looks only while its session is open. A new boundary needs an answer for each side, and for what travels between them. Without one, stay focused.

**9. Does the design have to change before the code?** That's a question of its own, because a focused change can need it too. One yes is enough:
- Would a sentence in the design be false afterward?
- Would somebody who knows the design be surprised by the code?
- Would undoing it take work in several places, or touch people outside the team?

What the design says decides this, and not the size of the change in the code. When you can't tell, ask the architect.

Where each one works best
- **Focused change.** The part with the duty can already decide, and what is missing can be seen and repaired there. You can test the explanation without moving any duty. **It doesn't work** when it hides a failure that several parts share. A sender can retry perfectly, while messages get lost before anybody saves them.
- **Shared promise or boundary.** Something brings the failure back after a good repair in one place. Several writers can each give the same thing away. Two parts mean different things by one word. Or a part keeps needing a release that the others hold up. **It doesn't work** when the boundary exists only in name. The parts still share the data, the supplier or the release, and there is more delay and more to look after.

When both keep the promise at the same cost, either one is fine.

What each one costs

| | Focused change | Shared promise or boundary |
| --- | --- | --- |
| **Tests** | One owner to follow. The test still goes all the way to the real result, with the failure that started this | Every caller, the data that is stored already, and recovery while old and new versions run side by side |
| **Work** | Little to check. The same repair in caller after caller says that the rule needs one home | More to settle and build. It can end a wait or a cause that keeps coming back. While the boundary isn't stable, both sides change each time |
| **Speed and load** | A worker with a limit can take work off a busy path. What they share stays shared | A part can have its own capacity. Network delay, old data and a common supplier can eat the gain |
| **Private data** | The same access as before. Check each new caller and each new field | Fewer parts can see it. Each new interface and each copy is one more place to guard, to log and to clean up |
| **Running it** | One place to look | One more contract, release and duty, and somebody for each |
| **Getting there** | Install it, and see it work | Waiting work moves along under the numbers that it has, or it's done twice. The old part has to lose its right to act. What is already on its way can still arrive |

What combines, and what clashes
- **One cause can need both.** The defect gets its repair, and the alarm that was missing gets a design change. Give each its own ticket, so that the repair doesn't wait for the decision.
- **While it does harm,** a promise that exists may be restored first, and the design decision is written down afterward. A new promise is never made that way. A change to the live system still takes the owner's yes, or a line in `live_system.md` that covers it.
- **A worker can run by itself, and still go out with the rest.** Its own process, its own release and its own data are three decisions.
- **Faster review or a better order of work changes no boundary.** Don't split a part because its work waits for review.
- **One owner for a decision clashes with a second part that writes the same data.** Send that part through the owner's way in.
- **Two parts that share a private table can't count on releases of their own,** whatever the drawing says.
- **Neither option tells you that the result arrived.** Saved and sent are earlier steps. Somebody still has to look, or a check that starts from what was owed.

What would change the answer

Before you split a part off for its release, rehearse both ways with the same waiting work. Time them from the finished repair until the right result arrives, with every check that each way needs.

| What you find | Where it leads |
| --- | --- |
| The shared release brings the repair out in time | Keep one release |
| The part that was split off still waits for the same supplier, store or release | The boundary doesn't reach the cause. Change what they share, or put them back together |
| Several ways in still decide differently, although they use the same operation | The words aren't settled. Agree on the rule with the owner. When only one way goes around the guard, close that one |
| Finished work waits for review, and the boundary works | Start less at once, or get more review. Splitting won't help |
| It also fails on days without a report, or nobody can take the alarm | First a check that sees every case, and a person who can act. Then ask again |

When the architect and the developer disagree, they agree on one test or example that would settle it for both. The developer runs it. If that doesn't settle it, the owner decides.

Then open
- `subjects/find_the_cause.md` when the cause isn't shown (developer)
- `subjects/testing.md` for a focused change: a test that fails first
- `cache/describing/design_models_and_patches.md` for a design change (architect)
- `subjects/parts_and_boundaries.md` when a duty moves
- `subjects/contracts_between_parts.md` when a promise between parts changes
- `subjects/rules_that_must_never_break.md` when two can take the same thing
- `cache/failure/transactional_outbox.md` when work gets lost between saving and sending (developer)
- `cache/deployment/which_one_fits_modular_monolith_or_microservices.md` when a part should go out by itself
- `cache/practices/which_one_fits_release_frequency_and_control.md` when finished work waits
- `cache/running/monitoring.md` when nobody noticed
- `team_onboarding/default/software_development/playbooks/the_design_doesnt_fit.md` (developer) and `working/answer_a_pushback.md` (architect) when you don't agree
