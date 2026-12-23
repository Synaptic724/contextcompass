# Which one fits: When does an object pattern earn its place?

Purpose
- Decide whether Strategy, Observer or Mediator pays for its extra parts, or whether a function, a table or a direct call does the same job.

Use it when
- A design or a plan adds an interface, a subscription or a coordinator, and nobody has said yet which change it makes easier.
- Several callers carry a copy of the same choice between rules.
- The code that makes a change keeps a growing list of views to tell.
- Controls clear, refresh or enable each other, and the order keeps going wrong.

The options

These are three separate decisions. One system can answer each of them differently.

- **Named function**, to calculate an answer: one rule in one place. The plain way.
- **Value table**, to calculate an answer: one calculation, and a table with the values that differ. Also plain.
- **Strategy**, to calculate an answer: the caller runs one algorithm out of a family that keeps one contract. A function that is passed in is already a Strategy. An object is another way to write it.
- **Direct call**, to tell others of a change: the code that makes the change calls the known recipient and sees the result. The plain way.
- **Observer**, to tell others of a change: the thing that changes tells whoever has registered. Views come and go, and its code stays the same.
- **Direct calls between controls, or one handler**, to make parts react to each other: a fixed relation, or one place that gets every edit and updates the parts in order. The plain way.
- **Mediator**, to make parts react to each other: a coordinator holds the rules of the interaction, and the parts don't know each other.

Ask first

| Question | If the answer is | It points to |
| --- | --- | --- |
| Take the same candidates. When would two approved rules choose differently, and which facts cause it? | The same formula with other values | One function and a table. Use the cases to check that the table holds the whole difference |
| | Another calculation, with the same allowed candidates and the same meaning of the result | Strategy. Pass in two named functions before you write classes |
| Who picks the rule, and when does it change? | One rule for each release, one team | A direct function. Note the rule in the decisions that it made |
| | Several rules are live at once, for example by site or by period | One place that selects, and that refuses an unknown setting. Keep the rule and its inputs with each decision |
| What happens when a fact is missing, two candidates tie, or nobody qualifies? | Not settled yet | Settle it first. Rules that differ here can't replace each other. Moving on to another rule after a failure is a business decision of its own |
| Who has to hear about a change, and which of them come and go? | One known view, or a short fixed list | Direct calls |
| | Views that open and close on their own | Observer |
| Can a recipient miss a change? | Yes, the next version or a fresh read repairs it | Observer or a direct call, each with a way to refresh |
| | No, the caller needs its answer before it goes on | A direct call |
| | No, something is owed even after a crash | A task that is saved with the change and has one owner. No option here replaces it |
| When one control changes, which others clear, refresh or enable, and in what order? Show the path of the calls today. | One handler sees every input | Keep the handler |
| | Several reused controls each hold a part of the same rule, and that rule already changes | Mediator |
| Do the screens that share these controls need the same reactions? | No, each has its own sequence | One handler for each screen. A shared mediator would need a branch for each |
| Can a redraw look like an edit, or can replies arrive out of order? | Yes | This decides nothing. A handler and a mediator both have to mark where input came from, and which request a reply belongs to |
| Who may see each field that is passed along? | Not everyone | Give optional views a small summary of their own. Protected data takes the checked and logged route in every option |

An example of the first question. A repair shop ranks jobs by days waited, plus a bonus for members. Ann has waited 10 days. Bo has waited 7 days and is a member. With a bonus of 1, Ann goes first, 10 to 8. With a bonus of 5, Bo does, 12 to 10. That is one formula with two values, so it is a table. "Members first, then the longest wait" is another calculation, so it is a second function. If Ann were a member too, both rules would pick her, and the case would show nothing. A job that can't be done with the parts in stock is left out before any rule runs.

Where each one works best
- **Named function.** Best for one rule with real logic. A short choice between functions is fine too, while the rules are few, change together and ship together. It stops working when a second live rule calculates differently and several callers choose for themselves.
- **Value table.** Best for a closed set of differences that a reviewer can read as data, such as the highest weight for each parcel size. It stops working when scores and flags start to describe different workflows. If it takes a page to explain the rule through its settings, two named functions are clearer.
- **Strategy.** Best when real alternatives calculate differently behind one contract, when several callers repeat the same switch, or when a rule needs tests of its own. The number of branches says less. An object pays off when a rule has its own setup to check, or has to explain its choice. It doesn't fit when callers have to know the special inputs of each rule, or when the object only returns a number from a table.
- **Direct call.** Best when the recipient is fixed, its answer matters, or a reader has to see the order in one place. Give a failed display a result of its own, so that a saved change never looks like a failed one. It stops working when the caller has to track which views are open.
- **Observer.** Best when recipients come and go on their own, and none of them decides whether the change succeeds. One view that really detaches can be reason enough. Several permanent views with one lifetime are still a short list of calls. It doesn't fit a required answer, work that is owed, or steps in a fixed order.
- **Direct calls between controls, or one handler.** Best for two controls with a one-way relation, and for a form whose handler already gets every input. That handler plays the part of the mediator. It stops working when the order hides in calls between the controls, and each one starts to rely on the timing of the others.
- **Mediator.** Best for controls that are reused or replaced on their own, while their effect on each other keeps changing. It doesn't fit when it would become the place for every screen and every policy. It may decide what a screen shows. The application still decides whether the action is allowed.

A binding need can justify the extra parts early, such as two approved rules that must both be live in the first release. A guess about a later variant has to pay for its code and its tests today. Two live paths that disagree about a protected rule are reason enough to give that rule one owner now. The options can also tie, for example when one handler still shows a whole form with many controls. A new object then adds structure and takes no trouble away.

What each one costs

| Option | To read and change | To test | Time and load | Access to data |
| --- | --- | --- | --- | --- |
| Function or table | One place shows the rule. It gets costly when normal changes keep crossing the same callers | Call it. For a table, test every row in use and a category that isn't in it | One call or one lookup | The inputs are visible. A changed value is a business decision |
| Strategy | Each algorithm changes alone. The reader has to find the active one and its guarantees | Every rule on the same inputs, and one input on which they differ, through the real setup | One more call. The algorithm and the data that it reads decide the rest | Give each rule only the facts it needs. Access to a store widens the review |
| Direct call | The call shows the recipient and the order. The caller changes for every new view | Follow the result and the failure at the call | Drawing costs the same either way | One route, easy to inspect |
| Observer | Views join without an edit. The reader has to find who has registered, and for how long | Opening, closing, late updates and a failed view, through real registration | The caller waits for callbacks, or there is a queue with rules for outdated updates | Every subscription is another way out for data |
| Direct calls or one handler | One small handler shows everything. Scattered calls get costly when the same rule changes in reused controls | One small test for the form. Scattered calls need one for every path | One read for each edit. Controls that each look something up repeat the work | A narrow message to a known neighbor |
| Mediator | The interaction changes in one place. It blocks everyone if it collects unrelated screens | The whole sequence with stand-ins, then real edits on the assembled screen | One read for each edit, and a check that the reply still belongs to it | It sees what every part shows. Give it only what this form needs |

What combines, and what clashes
- They answer separate questions, so one flow can use them all. A call returns the definite result. Observers refresh optional views. A saved task carries what is owed. A function or a Strategy picks the candidate. A mediator orders the controls before the form calls the application.
- A mediator can get its edits through direct callbacks, or by observing the controls.
- An ordered sequence and a list of observers clash. Nobody promises the order of the observers.
- Two owners for one effect clash. If a listener refunds an order when it hears of the cancellation, and a worker owns the same refund, the customer is paid twice.
- A saved task can run again after a crash. A repeat is harmless outside the system only if the other side recognizes the same request key, or can say what happened to the first try.
- None of the options replaces the check at the write. A ranked candidate and an enabled button are only permission to try.

What would change the answer

| Today | What would reverse it | What to do then |
| --- | --- | --- |
| Function or table | Two rules are needed that calculate differently, and the same branches show up in several callers | Pass in named functions before you build classes. Test the choice with a case on which the rules differ |
| Strategy | The rules have become one calculation with settings, or only one is still live | Go back to a function or a table. Keep what explains the decisions that still stand. Remove the choice when its last caller has moved |
| Direct call | Independent views are added, and the caller keeps changing to track which are open | Register views, and give each one its starting picture in the same step |
| Observer | The views share one lifetime now, or a recipient has to answer before the caller goes on | One direct refresh, or a direct call. A required effect that may finish later gets a saved task |
| One handler | The coordination spreads over reused controls, or separate slow reads already leave the screen inconsistent | Follow one edit and one late reply through both designs. Take the one that owns the order clearly |
| Mediator | The controls were merged into one form, or each screen needs a branch of its own | One handler for each real sequence. Keep the tests for order, late replies, redraws and refusals |

Then open
- `cache/objects/strategy.md`, `cache/objects/observer.md` or `cache/objects/mediator.md`: a developer builds that option.
- `cache/objects/behavioral.md`: an architect writes one of them into a design, or asks about another pattern of this family. A developer opens that pattern's own skill, such as `cache/objects/state.md`.
- `cache/data/functional.md`: a named function has to give the same answer again from recorded facts.
- `cache/failure/transactional_outbox.md`: a developer saves a task for work that is owed. The architect opens `cache/failure/resilience.md`.
- `cache/objects/which_one_fits_creating_objects.md`: the question is who makes the object.
- `cache/objects/which_one_fits_adding_behavior_around_an_object.md`: the question is about something around a call, such as a check or a translation.
