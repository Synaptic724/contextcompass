# Which one fits: How should an object gain behavior around an operation?

Purpose
- Choose between direct code, a Decorator, a Proxy, an Adapter and a subclass, when something has to happen around an existing call.

Use it when
- A call needs something around it: a translation, a record, a check, a delayed load or a framework hook.
- A plan has a wrapper in it, and nobody has said which job it does.
- Several callers repeat the same step before or after the same call.
- Someone wants to put a cache, a counter or a journal in front of an operation that others rely on.

The options
- **Direct code in one named operation.** Put the conversion, the step or the check where it's needed. A helper keeps shared code in one place, and a collaborator that is passed in can be replaced. Such as: one receipt screen that turns a currency code into a name.
- **Decorator.** A wrapper with the same interface adds something before or after it passes the call on. Such as: a trial count on mail orders and a timer on pickup orders.
- **Proxy.** A stand-in with the same interface decides when, how or whether the caller reaches the real object. Such as: a delivery photo that only the sender may open.
- **Adapter.** A translator gives an existing component the interface that the caller expects. Such as: two couriers with their own codes and time formats.
- **Subclass.** A more specific class overrides behavior at an extension point that its parent supports. Such as: a printing framework that calls `footer()` on your type after it has printed the lines.

In code, several of these look the same: one object holds another and calls it. So name the job first. What does the reply mean, who may have it, or what else has to be recorded?

Ask first

| Ask | If the answer is | It points to |
| --- | --- | --- |
| What may people say or do after a successful answer? | It tells what the source says now | Keep that promise on every route. When the source can't be asked, the answer is "unavailable", never an older one |
| | A recent answer is fine when its age and origin are shown | A separate operation for recent answers. At every use, check the permission, the age, and which site or account the answer belongs to |
| What exactly differs between what exists and what the caller needs? | One field or code, in one operation | A function or a small table |
| | Meanings, time formats or a series of calls, for several callers | An Adapter |
| | The existing source lacks a fact that the caller needs | No wrapper. Find another source, promise less, or answer "unavailable" |
| Is the extra step the same for every call? | Yes | Direct code in the operation |
| | No. Several implementations need different combinations | A Decorator |
| What should the caller get when the extra step itself fails? | A refusal | A required step. Put that refusal into the contract first |
| | The normal answer | A best-effort step, which never stops the call |
| What does a record or a count have to prove? | One admitted request, even when it's retried. It has passed the checks on who may do this and whether the input is valid | Record at admission, under a key that belongs to that request. A cached answer counts too |
| | Every attempt, or every read of protected data | Record where that work happens, with a key for each event |
| Can permission change while the answer is on its way? Who else can reach the real object? | Yes, or there are several routes | One rule that is enforced when the answer is released. A Proxy can carry it, if nobody can go around it |
| | One operation already controls the only route | A check in that operation |
| Does a framework need a subtype, and where does it call the override? | At a documented hook, after the mandatory steps | A subclass, for one stable variation |
| | It accepts a collaborator, or the variation is picked per object | Direct code or a wrapper first |
| Which work would a delayed load really avoid? | Many people never open the costly thing | A Proxy that loads on first use. Compare it with loading when that view opens |
| | Everyone needs it at once | Load at a visible point, and handle the failure there |

Where each one works best

Take one real, recent change, and follow its edits through each option. Compare the options on the same contract: accepted inputs, what a result means, refusals, failures and records. The small version has to keep all of that too.

| Option | Works best when | Doesn't when |
| --- | --- | --- |
| Direct code | One operation owns the route, and the step is the same for every call. The whole order is visible in one place | Several entry points copy the parts they need, and the copies start to differ |
| Decorator | Independent, optional additions are chosen per object, across several implementations with the same contract | Every call always does the step. Or the step is a rule that must never be missing |
| Proxy | Several callers need the same thing, under one real rule for access, loading or reaching it remotely | One operation already controls it. Or another route reaches the real object without the check |
| Adapter | Several callers need the same translation, it takes more than one call, or suppliers change behind a stable contract | One small value is converted once. Or the supplier lacks a fact that the contract needs |
| Subclass | The framework picks the subtype, the parent fixes the order of the steps, and the variation is the same for every object of the type | The variation is picked per object. Or features combine, and each combination would need its own class. Or the override changes what callers of the parent rely on, such as accepted inputs, failures or the order of the checks |

What each one costs

| | Direct code | Decorator | Proxy | Adapter | Subclass |
| --- | --- | --- | --- | --- | --- |
| To change | The order is visible. Copies have to be changed one by one | Additions change on their own. The reader has to look up the installed order | The rule has one home. Every way around it needs a review | Supplier changes stay in one place. A change in the contract reaches every adapter | One fixed variation is easy to find. A change in the parent reaches every subclass |
| To test | The real operation, with its refusals and failures | Each addition, and the assembled stack | The check, permission withdrawn midway, stored answers and every way around | Real replies, replies for the wrong site, missing facts and errors | The parent's contract cases on the child, and whether the framework really calls the hook |
| To run | Often one call | Its own work, such as another write | Can save a load. Adds a check or a remote call | Copies data. One call can become several | Runs for every object of the type |
| To keep private | One path that is easy to follow | Each addition gets only the fields it needs | Works only when nothing goes around it | Drops the supplier's extra fields. Can't decide permission | An override can skip a check that the parent makes |
| When it fails | You see which step failed | A required and an optional addition fail differently. A retry can repeat the added effect | The error can appear at first use. A lost reply isn't a "no" | Bad data, a refusal and an outage are three outcomes | A stricter entry or a new kind of failure breaks callers of the parent |
| To set up | Least | Wiring, and tests of the order | Someone has to own permission and freshness | Little for a mapping. More for a series of calls with state | Little at a supported hook. Much for a family of classes |

What combines, and what clashes
- **They stack, because they answer different questions.** An Adapter settles what the reply means, a Proxy who may have it, and a Decorator what gets recorded. Direct code can put them together. If a framework needs a subtype, its override can call the same Adapter.
- **A recorder and a cache.** The order of the wrappers is part of the contract. Outside the cache, the recorder sees every admitted request. Inside, it sees only the reads that reach the source.
- **A recorder and a retry.** Outside the retry, there is one record for each request. Inside, there is one for each attempt, as long as each attempt gets a new id.
- **A cache and a promise of "current".** A stored answer is never evidence of what is current. The same stored answer fits a source that has changed and one that hasn't. So a cache changes the promise, not only the cost.
- **A late refusal and an access log.** A refusal just before release still leaves a protected read. Log it where the data is read, also when it's read from a cache.
- **An access rule and an optional wrapper.** Never make an access rule depend on someone attaching a wrapper. It belongs where every route has to pass.
- **A subclass for every combination.** Two suppliers with a record and a count already make a family of classes. Use direct calls or wrappers there.

What would change the answer

| You chose | Look again when | What has to survive the change |
| --- | --- | --- |
| Direct code | The translations for two suppliers change separately, optional steps differ between callers, or copies of a check have drifted apart | The same results, refusals, fields and records for every caller |
| Decorator | The trial ends, or the step becomes mandatory everywhere | A step that stays moves into the operation, at the same place in the order. A required access log stays when a trial count goes |
| Proxy | One operation now controls the real object, or every caller needs the costly thing at the same point | Permission, release, cleanup and freshness, tested on every route before the proxy goes |
| Adapter | The supplier offers the contract itself, and passes the same cases | The old route for records that still belong to the old supplier. Permission and logging stay in the application |
| Subclass | The hook is gone, the variation is picked per object, or the combinations multiply | The parent's contract, order and failures, tested through the real caller |

Then open
- Direct code: nothing more. The developer opens `cache/principles/refactoring.md` when copies have to move into one operation first.
- Decorator: `cache/objects/decorator.md`, for the developer.
- Proxy: `cache/objects/proxy.md`, for the developer. Add `subjects/security.md` when it carries an access rule.
- Adapter: `cache/objects/adapter.md`, for the developer. Open `cache/dependencies/hexagonal.md` when every outside system has to sit behind such a contract.
- Subclass: `cache/objects/template_method.md`, for the developer, when a parent owns the steps. For what a subtype has to keep, open `cache/principles/solid.md` (developer) or `cache/domain/object_oriented.md` (architect).
- The architect opens `cache/objects/structural.md` for what each pattern changes in a promise.
- `cache/objects/which_one_fits_when_an_object_pattern_earns_its_place.md` when the question is about choosing a rule, telling others about a change, or coordinating several objects.
- `cache/contracts/which_one_fits_cross_cutting_concerns.md` when one policy, such as timing or an access check, has to run in several parts that have nothing else in common.
