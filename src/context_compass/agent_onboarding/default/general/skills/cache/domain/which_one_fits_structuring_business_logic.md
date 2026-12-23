# Which one fits: How should a team structure its business logic?

Purpose
- Pick one home for each business rule, so that every path that needs the rule gets the same answer.

Use it when
- More than one path needs the same decision, and nobody can say which code owns it.
- A preview, a report or an explanation of an old decision needs the rule, and may not change anything.
- Several operations change one lasting thing, such as an order, and it's unclear which changes are allowed.
- A procedure that was easy to read has started to repeat another one.

The options
- **Transaction script, the plain way.** One procedure for each operation. It reads the facts, applies the rules and writes, all in one transaction. When a rule gets a second caller, both call the same helper.
- **Functional design.** Facts are values that never change. Decisions are pure functions: the same arguments always give the same answer, and nothing else happens. Code at the edges reads the facts and applies the result.
- **Object-oriented analysis and design (OOAD).** Use cases and a model of the subject show which object owns each rule, how the objects work together, and which changes a lasting thing allows.
- **An object with pure policy inside.** A named object owns what may happen to it, and hands the calculation to a pure function. Reading, saving and sending stay in the code around them.

None of the four protects a save. Each one needs the same guarded write: a version check or a database constraint that refuses the save when the facts behind the decision have changed, or a lock that's held from the read to the save. Each one needs the same access checks, and the same way to recover after a lost reply. Compare the options with all of that in place. Otherwise the richer option gets credit for protection that the script can have too.

Ask first

| Ask | The answer | It points to |
| --- | --- | --- |
| Do the project's settings already decide it? | A method is `locked` | Use it. If it fits badly, say so once, with the reason. The owner decides |
| | The setting is `choose` | Offer only what's on its list, with the plain way beside it |
| Who needs to reach the same decision from the same facts? | Several paths, and some of them only preview, report or explain | Functional design: one pure function over facts that are passed in |
| | One caller that rarely changes | Transaction script |
| What stays the same thing while its state changes? | People follow one thing through several actions, and some actions rule out others | OOAD. A pure function from one state to the next also works, and also keeps the identity |
| What changes most often? | One calculation, while the rest stays | A pure function for that calculation, inside whatever you have |
| | The states, and who takes part in them | OOAD |
| When do the facts arrive? | The next step needs an outside reply, or each path needs other reads | Direct code that reads and acts in order, with small pure functions between the steps. Don't fetch everything up front |
| What can change between the decision and the save? | Other requests, a cancellation, an import | No style settles this. Guard every fact that the decision used, and find the writer that goes around the guard |
| What should happen when a request repeats after a lost reply? | The caller gets the first result, and nothing happens twice | No style settles this either. Save a request key with the result, in the same transaction |
| Which data may the decision and its tests see? | Only some of it | Pass in only those facts, in every option |
| Who will check the outcomes that aren't allowed? | A team that wants every outcome spelled out, in a language that doesn't enforce it | A small set of named outcomes, and a test for every invalid input. Check what the type checker really reports before you rely on it |

Where each one works best

- **Transaction script.** It works best when one short, stable operation owns its decision, and its reads and writes fit in one path. The plain way is enough when nobody needs a separate preview or replay, and the guarded write already passes the failure cases under "What would change the answer". It stops working when the same rule sits in two procedures with small differences. Each procedure still reads well at that point, so follow the rule and not the procedure.
- **Functional design.** It works best when a judgment follows from a clear set of values, several paths need it, and the policy changes on its own schedule. Start with one pure function. A whole workflow in this style pays only when several decisions have to be inspected or resumed between effects. It works badly when each step waits for a fresh read or an outside reply. A big bundle of facts then costs reads that nobody needs, gets old before it's used, and hides a simple sequence.
- **OOAD.** It works best when several operations keep changing one lasting thing, and what's allowed depends on its state, on who else takes part, or on what happened before. Walk through the interactions that can fail, and draw the life of the thing, before you decide how many classes there are. It works badly when "it has an identity" becomes the excuse for an object that everybody may change, or for a wide web of collaborators. An object can guard its own changes and still not see another one that needs the same van.
- **An object with pure policy inside.** It works best when one calculation inside a workflow with states changes on its own. It works badly when the function only repeats its caller, or needs the whole object. Then there's one more layer, and nobody knows which one wins.

Strict access rules, or a duty to explain decisions later, fit every option. Decide first what may be read and where the result is written. A large bundle of input facts can spread more private data than one narrow query.

What each one costs

| | Transaction script | Functional design | OOAD | Object with pure policy |
| --- | --- | --- | --- | --- |
| **Changing it** | One operation reads from top to bottom. Copied rules drift apart | Inputs and outcomes are visible. A new kind of outcome reaches every caller | The lasting thing and its allowed changes have one home. Too many collaborators hide who decides | Each rule sits where it belongs. A second copy at the seam makes two owners |
| **Testing it** | One test through the database shows the whole outcome of a small operation | Every case runs without a database. Choosing the facts, the guard and the effects still need real tests | The rules of one object alone, and a sequence across objects. Storage and wiring still need real tests | Small tests for the policy, and one real path for the whole |
| **Speed** | Lean queries. A slow outside call inside the transaction holds everything up | Copies, and reads that turn out not to be needed | Extra loading when one object pulls in others | Cheap if the facts are loaded once. Wasteful if the object and the code around it both query |
| **Load** | One guarded store carries modest work | Pure work can be repeated or batched. The save still has to coordinate | One busy shared thing is still a bottleneck | The read-only policy can scale alone. The writer stays guarded |
| **Private data** | A few known reads are easy to check. Admin scripts need the same rules | Only the needed facts go in. Check access where data comes in, leaves and is saved | One place for sensitive changes. A private field protects nothing at run time | Check every way into the object, and every path to its storage |
| **The team** | Little to learn. More coordination when related procedures multiply | Somebody has to check purity and handle unfamiliar outcomes | Time to build the model, and to keep it true | Cheap inside one part. Expensive across teams or in many layers |
| **First delivery** | Usually the fastest for one stable operation | Fast for a clear calculation. Collecting the facts can take longer than the rule | A short sketch of the life cycle can settle a risky step early. Guessed class trees slow the first feature down | Add it when the reuse is real. The current path stays the first working version |

What combines, and what clashes

- **Combines: the object says whether it may change, and a pure function says whether the change fits.** In a parcel service, the parcel knows that it was already returned. A function over the van's route knows that Thursday morning has room. A preview that says "you can move this delivery" has to ask both, and the save has to ask both again.
- **Combines: a pure core, with ordinary objects around it for storage and messages.**
- **Needs: one operation with the authority to save.** It writes the accepted change and records the follow-up work. The pure function and the object only propose.
- **Needs, for an exact replay of an old decision: the facts that it used, the time that it used, and the version of the rule.** If one of them is gone, say that an exact replay isn't possible. Today's rule on today's facts answers another question.
- **Clashes: the same rule in the object and in a free function.** Keep one, and send every caller there.
- **Clashes: a method that reads the clock, a changing setting or its own storage, when the decision has to be replayed or shared.** Decide when each fact is observed, and pass it in. If a later step needs a new read, make that read visible between the two decisions.
- **Overlaps: an object's states and a set of named outcomes.** Both can keep "canceled" apart from "placed", so one is enough. Neither stops two saves that collide. "Is this state valid?", "is this change allowed?" and "is it still free at the save?" are three different checks.
- **Two categories of the config.** OOAD is under `domain`. Functional design is under `data`. A lock on one says nothing about the other.

What would change the answer

- **Toward a script:** one short operation owns the rule, nobody needs a separate preview or replay, and its guarded write passes the failure cases below. Extract the calculation when it starts to repeat.
- **Toward functional design:** more paths need the same decision without effects, or a changed rule has to be tried on old facts that you're allowed to keep.
- **Toward OOAD or the mix:** related changes to one lasting thing keep turning up in different paths, and it's hard to say which operation owns each one.
- **Toward a smaller pure core:** most new steps depend on one outside reply after another.
- **Toward no change of style at all:** one of these failure cases doesn't pass. Fix the save, because no style closes them.
  - Two requests take the last one. A pure check, or two loaded objects, both say yes on the same old facts. One save wins, and the loser keeps what they had before.
  - A cancellation and a change arrive together. Try both orders.
  - The reply gets lost, and the request comes again. There's one result and one follow-up. The same key with other details is refused.
  - A follow-up job from before the change comes due. It checks the current state before it acts, and waits when it can't check.
  - An outdated client sends an old version. The change is refused, or decided again on the current facts.
  - A timeout gets read as "it didn't happen". It means "unknown".

Then open
- `cache/storage/transaction_script.md` (developer) or `cache/storage/enterprise.md` (architect): the plain way is enough, or you want the patterns around it.
- `cache/data/functional.md`: several paths need the same decision without effects.
- `cache/domain/object_oriented.md`: one lasting thing with a life of its own.
- `cache/construction/which_one_fits_tests_and_object_responsibilities.md`: several objects could own the rule, and each one knows only some of the facts. Responsibility-driven design is an option there.
- `cache/storage/functional_core.md`: pure policy inside an object, or inside a thin layer that reads and writes.
- `cache/storage/which_one_fits_keeping_logic_pure.md`: the only question left is how pure the logic has to be.
- `cache/domain/domain_driven.md`: people don't agree on what the words mean.
- `cache/domain/which_one_fits_modelling_a_crud_application.md`: most of the system only edits records.
