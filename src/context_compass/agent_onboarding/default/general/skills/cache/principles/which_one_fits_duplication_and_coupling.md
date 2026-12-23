# Which one fits: When does removing duplication create too much coupling?

Purpose
- Decide whether similar code becomes one shared operation, shares only a small common part, or stays separate.

Use it when
- Two or more places hold similar code, and someone wants to merge them.
- A shared helper keeps growing flags, options or exceptions for its callers.
- A correction was made in one place and forgotten in another.
- A plan moves common code into a shared package or a shared service.

The options
- **Keep it local** (the plain way). Each operation keeps the rules that it owns, even when some of the lines look alike.
- **One operation for one decision.** One part owns the common rule, and every caller that needs this decision goes through it.
- **Share the stable part, keep the policies apart.** The common code reaches only as far as the inputs, the results and the reasons to change are the same.

Ask first
- Compare decisions, not lines. Two pieces are duplicates when they hold the same knowledge: one rule that changes everywhere for the same reason. Lines that only look alike aren't duplicates.
- Every shared piece adds coupling: one part now depends on another part's meaning, behavior, structure or timing. That's right when the places have to change together. It's too much when it ties together places that change for different reasons.
- The owner or the design answers the first two questions, and says what is planned. The code, and the way its parts get released, answer the others.

| Ask | If the answer is | It points to |
| --- | --- | --- |
| If this rule changes, which other places must change their answer for the same reason? | All of them. It's one promise | One operation |
| | Only this one. The others serve other people, or another purpose | Keep them local. Share a calculation at most |
| What happens when the copies disagree? | A promise breaks: two people get the last seat, or a refund is paid that isn't due | One operation, already at the second copy |
| | Nothing. Two labels or two reports differ | Let them differ. Wait for a third copy before you extract anything, because two copies don't show yet what varies |
| Who has the facts, and who can protect them while others write? | One part has them, and it does the writing | Put the rule there |
| | Two parts each have some, or the facts can change before the write | The operation that can check all of it together when it commits. A shared helper only calculates with the facts that it was given |
| What does each caller rely on? | A result with a stable meaning | Hide the rest behind that operation |
| | The order of rows, a provider's status text, a guessed time | Find those callers first, and move them. A new name doesn't remove the dependency |
| Is the difference here now, or only possible? | A second provider or a second policy is part of this release | Protect that one difference with the lightest thing that works: data, then a function, then an interface, then an adapter |
| | It's only possible, and the direct code is easy to change | Keep it local. The next real change shows where to cut |
| Who has to adapt when the shared part changes or fails? | Callers that are released together | A shared function or module is cheap |
| | Callers that are released on their own | Separate policies, or a shared contract with versions. Count the time in which the old form and the new one both have to work |

- Still in doubt? Walk two changes through each option. First change what the rule means. Then change only one caller, or only one technology. See who has to edit, who has to check, who has to release together, and who repairs a failure. A shared operation that helps with the first change can hurt with the second.

Where each one works best

**Keep it local**
- Works best when each piece has its own reason to change, and a third caller would want its own variant.
- Also when there's one caller and one stable mechanism, or when the common shape isn't clear yet.
- Give each piece a name that says what it decides, and tests for its own outcomes. That's often cheaper than switches in a shared function.
- A rule that already lives in one part still gets called there. Local doesn't mean a new copy of it.
- Fails when the lines express one rule. Each copy is another chance to forget a caller. Tests that check each screen alone stay green while two screens start to promise different things.

**One operation for one decision**
- Works best when several routes have to keep the same rule now, and a missed edit in one of them would change what gets accepted.
- Send every affected write through it, old entry points included. One route around it, and the rule doesn't hold.
- Put the guard where the data gets written. An earlier "it's free" is only a hint, because someone else can write in between.
- Choose the smallest form. A function or a module in the same process can give one decision to everyone. With a shared package, released copies can disagree until everyone has upgraded. With a service, everyone depends on its network and shares its outages, and it has to keep old callers working.
- Fails when the callers have different reasons to change. The operation then collects unrelated policies, and everyone has to agree on every change.

**Share the stable part, keep the policies apart**
- Works best when callers agree on how a value is calculated, and differ in what they do with it: the rounding, the limit, the wording.
- Hand out the exact value, and let each policy round or compare for itself. Example: a shop shows "2 days left to return this" and rounds up. The return rule compares the exact deadline. If both use one rounded number, a change to the label changes who gets a refund.
- Fails when callers need different units, another order, or another kind of time, such as calendar days here and elapsed hours there. A function with a switch for each caller moves the decision to a place where it's harder to read.
- Not worth it when the common step is trivial. A subtraction is already in the language.

What each one costs

| | Keep it local | One operation | Share the stable part |
| --- | --- | --- | --- |
| Changing it | Each change stays next to its caller. A rule that is really common drifts apart | One decision changes once. The operation becomes a catch-all when unrelated callers add flags | Each policy changes alone. The common part needs a clear contract, or its assumptions spread |
| Testing it | Each piece alone. If the rule is really common, extra checks that all routes agree | The cases once, at the operation. Then the real routes to it, the ways around it, and two writes at the same time | The limits of the common part once. Then each policy's own outcomes |
| Speed | Nothing to translate. The same expensive lookup may run many times | The operation can batch. Many small calls, a long transaction or a network call can take most of the time | One calculation serves everyone. Each caller may still fetch the same facts again |
| Load | Independent work stays independent. Copies can't settle a conflict between two writers | A rule that is really common needs coordination. When the operation is overloaded, all callers feel it | The code runs inside each caller. The part that writes the data still has to keep it consistent |
| Privacy and access | Each route can fetch only what it needs. One route can forget its access check | One place checks and logs access. That's lost when it returns too much, or when someone reads the table directly | Small values spread little. Each policy needs its own privacy review |
| Effort now | The lowest, and easy to undo | Design and integration work. A private function is quick. A contract that other teams use isn't | One more boundary to learn. Quick when the common part already exists |
| Effort later | The same correction in several places, if the rule is really common | One place carries the changes, and has to keep old callers working | Small, as long as the common part stays stable |

What combines, and what clashes
- **One promise with several safeguards isn't duplication.** The code states the rule. The database enforces it when two people write at the same moment. A preview shows what seems free, and the write checks again. Keep all of them. Test them with the same cases, and add a real test with two writers at once. Taking out the database's guard "because the code checks already" brings the double booking back. Check that the guard covers the whole rule: a unique start time doesn't stop two bookings that overlap.
- **Hide the decision, show what the caller needs to act.** A shared operation can hide the storage, the provider and the algorithm. It has to show what the result covers, how current it is, and what a failure means. An adapter that turns "unknown" into "failed, safe to repeat" breaks the promise, even when its signature fits.
- **Share the access check, not the data.** For sensitive data, one place can check and log access for everyone. Each caller still gets only what it may see. If one call for each row is too slow, compare it with one call for the whole batch, under the same access rules.
- **"Don't repeat yourself" clashes with Single Responsibility** when similar code serves different people. The reason to change decides, not the look of the code.
- **Limited knowledge can turn into forwarding.** The Law of Demeter says that a part talks only to its close collaborators. That keeps callers out of another part's insides. Followed to the letter, it adds layers of methods that only pass a call on. Keep a method that protects a decision, and drop one that only forwards.
- **Depending on something stable in the same hands is cheap.** Don't build anything against it.
- **The three guides answer different questions, and each has its own way to go wrong.** Lead with the one that settles your doubt. You don't need an interface to show that you used it.

| Guide | It leads when | It goes wrong when |
| --- | --- | --- |
| SOLID | One helper changes for different groups of people, or a replacement fits only by its signature | Each step of one commitment becomes its own object, with its own idea of "done" |
| GRASP | Several parts each know a piece of the answer | Each part accepts its own half of a commitment that has to be made together |
| Information hiding | A decision that is likely to change would become something that every caller knows | It hides the one fact that callers need, such as how current an answer is. Then they guess |

What would change the answer
- **From separate to shared.** People have decided that it's one rule now, or the same correction keeps being made on several routes. Name the part that owns the rule. Bring the existing callers and the stored data along.
- **From shared to separate.** Changes for one group keep forcing flags, exceptions or a breaking version on the others. Move each policy back to its own place. Keep sharing the facts that are really common.
- **From visible details to a hidden decision.** A real change of vendor, storage or workflow now means edits at every caller. Put what they rely on behind one narrow operation.
- **From an abstraction to direct code.** There's one stable implementation and one caller, no test needs the seam, and the interface only passes values on. Check the behavior from outside, then inline it.
- **From many shared calls to one bigger call.** Measurements show repeated lookups or waiting at a real boundary. Keep the same access rules and the same consistency. Try one operation in the same process before you add a network call.
- **In every case, change the structure first and the rule after it.** Extract, inline or split without changing any answer. Then change the policy in a separate step. When callers are released on their own, let the old form and the new one work side by side until the last caller has moved. Both have to reach the same guarded write.
- **Write down which look-alikes stay separate on purpose,** and what would reopen the question. Otherwise the next reader merges them.

Then open
- `cache/principles/solid.md` (developer): you keep pieces local because they serve different people, or a replacement has to keep the same promises
- `cache/principles/grasp.md` (architect, developer): you want one operation, and have to choose the part that owns it
- `cache/principles/information_hiding.md` (architect, developer): you share a stable part and hide the rest, or callers know a storage layout, a provider's format or its timing
- `subjects/parts_and_boundaries.md` (architect, developer): the real question is which part should hold which rule
- `cache/principles/refactoring.md` (developer): you extract, inline or split existing code in small steps
- `subjects/rules_that_must_never_break.md` (architect, developer): the copies guard a rule that has to hold while others write
- `subjects/contracts_between_parts.md` (architect, developer): the callers are released on their own
- `cache/risk/which_one_fits_models_or_handwritten_code.md` (architect, developer): the copies are in programs that can't share code
