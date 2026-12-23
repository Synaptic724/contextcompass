# Behavioral patterns: design version

Purpose
- Decide which of these patterns a design needs, what each one changes in the promises of a part, and what to ask of a plan that uses one.

Use it when
- One thing in a collaboration has to vary on its own, and you can name it: the rule, the listener, the moment, the order, the stage or the operation.
- An owner or a plan names Chain of Responsibility, Command, Interpreter, Iterator, Mediator, Memento, Observer, State, Strategy, Template Method or Visitor.
- The same kind of change touches several files every time.
- A developer says that a pattern in the design doesn't pay.

## Don't use it when
- Plain code in one place keeps the rule, and gives the same answers when something fails.
- Only values differ. A table is enough.
- The variation is a guess. One supplier and an idea about the next one don't pay for an extension point today.
- Pieces of code only look alike. Three forms that differ in their colors share no rule.
- The real need is to survive a crash, reach another program or carry more load. These patterns work inside one program. By themselves they save nothing and add no capacity.

## Ask first
Begin with this one: which change hurt last, or is already promised? What had to change together, and why? Without an answer, stay with the plain way.

| Ask the owner | It points to | The plain way |
| --- | --- | --- |
| Show a case in which two of your rules choose differently. | Strategy, if the calculation differs | One function. A table, if only values differ |
| Who has to know at once, who can find out later, and who can miss it? | Observer, for views that come and go | A direct call. A saved task for whatever is owed |
| When this field changes, which others clear or refresh? | Mediator, if the same reused controls do it on several screens | One handler for the form |
| Does it happen now or later? What if things have changed by then? | Command, if it waits or runs in a batch | One function that every caller uses |
| What should "undo" take back, and for how long? | Memento, if several values change together | Keep the one old value |
| What can happen at each stage, and what is refused? | State, if the stages have data of their own, or if their behavior changes at different times | A table of stages, actions and answers |
| What should a person see when nobody can take the request? | Chain of Responsibility, if each handler knows its own | A direct call, or a lookup by the name in the request |
| Which searches do people need that the screen can't do? | Interpreter, if they combine, save and reuse them | Fixed filters |
| If a list changes while you work through it, what should you see? | Iterator, with a stated promise | A loop over a fixed list |
| Which steps are the same in every variant, and who writes the variants? | Template Method, if a framework expects subclasses | One function that takes the varying step |
| What comes next: more reports, or more kinds of things? | Visitor, for more reports over the same kinds | One function for each report, with a case for every kind |

## What it costs
- **Finding the active path.** Every extra call hides which rule, listener or handler really runs.
- **Tests.** A stand-in makes one part easy to test alone. The installed setup needs tests of its own, because a stand-in can behave differently.
- **Time and memory.** Kept snapshots, long lists of handlers, and listeners inside the call all cost something. Measure with the real load.
- **Privacy.** Every subscriber, waiting request and snapshot is another place where protected data can end up.
- **Upkeep.** The team has to know the setup, the lifetimes and the failures. An extension point that is used often shortens later changes. One that is seldom used only costs.

## How it shapes the parts
Some of these patterns change what a part promises. That belongs in the design, and often the owner has to decide it. The rest is the inside of a part, and the developer chooses it.

- **Change a promise:** Chain of Responsibility, Interpreter, Memento and Observer.
- **Change one only under a condition:** Command, when the request runs later. Iterator, when someone relies on having seen everything. Template Method and Visitor, when others write the subclasses, the types or the operations.
- **Need the promise with or without the pattern:** State and Strategy. The life cycle and the contract of a rule belong in the design. Whether they become objects, functions or a table doesn't.
- **Changes no promise to other parts:** Mediator. It moves the reactions on a screen into one place.

The bold rules have the same words in the developer's skill for each pattern. When you argue about one, argue about that sentence and its reason.

### Chain of Responsibility
- **Promise:** the caller gets new answers: the owner of the request (the handler that it belongs to) refuses, the owner can't answer now, a handler can't tell whether the request is its own, nobody takes it. Write what a person sees for each.
- **Cost:** the time to an answer and the search for a fault depend on the order of the handlers.
- **Rules:**
  - **Pass means "not mine", and nothing else.** Otherwise an outage sounds like an unknown request.
  - **A refusal stops the chain.** A default behind it would act on the wrong thing.
  - **An owner that can't answer now stops the chain too.** Nobody else can answer for it.
  - **Handlers don't share a scope, unless the design gives an order of precedence.** Otherwise the setup decides who owns a request.
  - **The chain finds the owner. The operation behind it decides.** An old request can find its owner after things have moved on.
- **Developer's choice:** one list, or links from handler to handler.
- **Back to plain when:** the old system is gone, or a stable part of the request names the owner.
- **Ask of the plan:** What is the installed order? What does a handler do when it can't tell?

### Command
- **Roles:** the invoker runs a request without knowing what is in it. The receiver carries it out.
- **Promise:** when it runs later, "done" becomes "accepted". Write what a late, a repeated and a refused request gets, and how long requests are kept.
- **Cost:** stored requests, their formats and the protected data in them need care for as long as they live.
- **Rules:**
  - **Capture the values when the intention is formed. Check them against the current facts when the command runs.** The target can change in between.
  - **The receiver owns the rules and the effect. The invoker knows neither.** The rules have to hold for every way in.
  - **A request that can be retried has a stable key, and the key is bound to the exact target and inputs.** Otherwise a retry acts twice, or reports someone else's success.
  - **Undo is for local changes. An effect that others have seen needs a new operation that compensates for it.** The seat that was given back may be taken by now.
  - **A group says whether part of it may succeed.** "All or nothing" needs one transaction around all of it.
- **Developer's choice:** a call that carries its values, an object or a stored record. The pattern needs no queue.
- **Back to plain when:** every call runs at once, and no stored request is waiting.
- **Ask of the plan:** Which values are captured? What happens if the target has changed?

### Interpreter
- **Promise:** the language is a contract with everyone who writes in it. Write the grammar, what a missing fact does, the limits, and what becomes of saved sentences.
- **Cost:** each operator brings messages, combinations to test and old sentences to move.
- **Rules:**
  - **The parser reads the whole input or refuses it.** Otherwise it quietly searches for something else.
  - **Every operator says what it does when a fact is missing.** "Not waterproof" and "nobody has checked" are two answers.
  - **The language filters what the reader may already see. It grants nothing.** Otherwise a search is a way around the access rules.
  - **A new version of the grammar is checked against the saved sentences first.** Nobody is watching when their meaning changes.
- **Developer's choice:** the parser, and the layout of the classes.
- **Back to plain when:** fixed filters cover every search that is still in use.
- **Ask of the plan:** Which search that people need can't be made with fixed filters?

### Iterator
- **Promise:** what a finished walk has covered. A snapshot covers one version. A restart begins again after a change. A live view can miss an item or show one twice.
- **Cost:** old versions need memory and a lifetime.
- **Rules:**
  - **Each walk has its own position.** One caller must not move another.
  - **The order is stated, with a tie-break.** Otherwise a resumed walk can skip an item.
  - **The walk says what a change does to it: snapshot, restart or live view.** The caller draws a conclusion from a finished walk.
  - **The checkpoint is written after the output is known to have succeeded.** It is the saved position for resuming, and a row that was read isn't yet processed.
- **Developer's choice:** the storage behind the walk.
- **Back to plain when:** the data is small and fixed, and nobody resumes.
- **Ask of the plan:** What does each caller conclude from a finished walk? Which test changes the data in the middle?

### Mediator
- **Promise:** none to other parts. Write which choices a change clears, and which decisions stay with the application.
- **Cost:** it easily collects the rules of every screen. Then every change has to go through it.
- **Rules:**
  - **The mediator decides how the parts react to each other. The application decides whether the action is allowed.** A rule on the screen is missing from every other way in.
  - **A redraw isn't an edit.** Otherwise the screen can set itself off in a loop.
  - **A late reply counts only if it belongs to the current selection.** Otherwise old options replace the new ones.
  - **One mediator serves one interaction.** Otherwise it has many reasons to change.
- **Developer's choice:** an object, or a small function if nothing has to be remembered.
- **Back to plain when:** the parts merge into one form, or each screen needs its own sequence.
- **Ask of the plan:** Why isn't one handler enough? What does the screen show when someone else was faster?

### Memento
- **Roles:** the originator owns the state and makes the snapshots. The caretaker keeps the history.
- **Promise:** what undo covers, how long it works, and what it does after someone else's edit.
- **Cost:** copies of the data, each with a lifetime, a format and an access rule.
- **Rules:**
  - **Only the originator reads a snapshot. The caretaker carries it.** The inside can then change without breaking the history.
  - **A restore needs the revision that the tracked edit made.** A revision is a number that goes up with every change. Without the check, undo wipes out a newer edit.
  - **A refused edit or restore changes nothing and keeps the undo entry.** Otherwise one failed attempt takes away the way back.
  - **A restore makes a new revision.** Others have to see that something has changed.
  - **Undo covers the draft only.** Others may have acted on what was published.
- **Developer's choice:** a token or a sealed value, and what is inside it.
- **Back to plain when:** every edit changes one value.
- **Ask of the plan:** Which edits change more than one value? What happens to undo after a restart?

### Observer
- **Promise:** "saved" no longer means that everyone has seen it. Write what a notice means, what a new view gets first, and how a view recovers after a miss.
- **Cost:** the place of the change no longer shows who reacts. Listeners inside the call add their time to it.
- **Rules:**
  - **An observer can't decide whether the change succeeds.** A broken screen must not undo a sale.
  - **Work that is owed doesn't go through an observer. It is saved with the change and has one owner.** A callback can stop halfway, and then nobody is responsible.
  - **A new observer gets its starting picture and its registration in one step.** If it reads first and registers later, a change in between is lost. Where one step isn't possible, register first, then read.
  - **An update counts only if the registration is still current and the version is newer than the one on display.** Updates can arrive late.
  - **No one relies on the order of the observers.** If the order matters, use one handler or a Mediator.
- **Developer's choice:** how callbacks are stored and called, and how a view looks.
- **Back to plain when:** the views share one lifetime, or a recipient has to answer before the caller goes on.
- **Ask of the plan:** Who ends each registration? What still gets done if the program stops right after the save?

### State
- **Promise:** the table is the promise: every state and action, with its condition, called the guard, its outcome and its time limit.
- **Cost:** a new action can touch every state. Stored states have to stay readable after a release.
- **Rules:**
  - **Every pair of state and action has an outcome that the caller sees.** Otherwise a gap looks like success.
  - **The object keeps its identity. Only its state changes.** Other code holds on to it.
  - **Guards and time limits are checked where the change is saved.** Two requests can both see a state that allows them.
  - **Saved state holds facts and a version, not a class name.** A name doesn't bring back a time limit or a waiting request.
- **Developer's choice:** a table or state objects.
- **Back to plain when:** the behavior shrinks to a few stable rows.
- **Ask of the plan:** What happens exactly at a time limit? Which states have data of their own, or behavior that changes at different times? If none has, a table in code is enough.

### Strategy
- **Promise:** one contract for every rule: inputs, ties, missing facts and "nobody qualifies". Write which rule applies, and who may change it.
- **Cost:** a reader has to find the active rule, its setup and its guarantees.
- **Rules:**
  - **Every strategy keeps the same contract.** Callers can't tell which one runs.
  - **What must hold for every strategy is checked outside of it.** Otherwise the one that forgets the rule breaks it.
  - **A strategy proposes. It doesn't save, send or reserve.** The facts can change before the write.
  - **The strategy is chosen in one place, and an unknown setting is refused.** A silent default runs a rule that nobody chose.
  - **Switching to another strategy after a failure is a change of policy, and the owner decides it.** It changes who gets served.
- **Developer's choice:** functions or objects.
- **Back to plain when:** one rule is left, or the rules differ only in values.
- **Ask of the plan:** On which input do two rules differ, and does a test run it through the real setup?

### Template Method
- **Promise:** changes when others write subclasses. Write which steps they have to fill in, which are optional hooks, what each one gets, and which may publish.
- **Cost:** everyone who writes a subclass has to know the whole sequence. A new stage can change every subclass.
- **Rules:**
  - **The base class owns the order and the checks. A subclass fills in the steps that are left open.** Copies of the sequence drift apart.
  - **The input is checked before the first open step runs.** Otherwise refused input leaves half an output.
  - **A required step has no default. An optional hook has a deliberate one.** An empty default hides a gap.
  - **A step doesn't publish, save or decide the outcome, unless the design says so.** A later step can still fail.
- **Developer's choice:** inheritance, or one function that takes the steps.
- **Back to plain when:** one step varies, and no framework asks for subclasses.
- **Ask of the plan:** Which framework asks for subclasses? Can production call a redefined operation?

### Visitor
- **Promise:** changes when others add types or operations. Write what happens to a pair that has no answer.
- **Cost:** a new operation is one new visitor. A new type needs an answer from every visitor.
- **Rules:**
  - **Every pair of type and operation has an explicit answer.** A quiet default gives a wrong total and no error.
  - **The walk has one owner.** Two loops count everything twice.
  - **A visitor that adds things up is new for each run.** A used one adds the last run to this one.
- **Developer's choice:** visitors, or one function for each operation with a case for every type. Both can keep the same grid.
- **Back to plain when:** types come faster than operations, or only one or two operations are left.
- **Ask of the plan:** Did the last changes add operations or types? Where is the filled grid?

## Rules
1. **Name the change before you add a pattern.** It hurts today, or it is already promised. An outside need can justify an extension point early, such as two suppliers that both have to run during a changeover.
2. **Give the plain way the same chance.** Use the same facts, the same way in and the same failures. One function can protect a hard rule, and a pattern can still scatter it.
3. **The write decides.** A ranking, a button and a handler only propose. The rule is checked again where the change is saved.
4. **Each effect has one owner.** A listener that cancels something when it hears of a cancellation can start a loop, or do it twice.
5. **Two live paths around one protected rule get one owner now.** Don't wait for a third copy.
6. **The design fixes the promise. The developer picks the form.** Different forms can keep the same promise.
7. **Say which protected fields may enter a callback, a queue, a log or a snapshot.** A pattern changes where data goes.

## Steps
1. Follow one real request from its way in to its end. Mark who decides, who changes state and who only reacts.
2. Write every answer that the caller can get, also for refused, late, repeated and unknown.
3. Name what varies, and find it in the table above.
4. Describe the smallest design that gives these answers. Run the same good and bad cases through it and through the pattern.
5. Show the owner what each one changes for people and what it costs, with the plain way beside it.
6. Write the promise into the design entry.
7. Write what would make the plain way win again.

## What to write in the design
- What varies, who decides it, and when.
- Every answer that a caller can get.
- What holds in every variant, and that the write checks it.
- Who owns each effect, and what still gets done after a crash.
- Which data each callback, queue or snapshot may hold, and what the developer is free to choose.
- In the HLD or SDD: the reason, the plain way that lost, and what would bring it back.

Name a pattern in the design entry only if the design depends on it. The project manager copies the name to the design ticket, and that opens the developer's skill.

## What to look for in a plan
- It names the change that gets easier, and says why plain code isn't enough.
- It follows the real way in, to the rule, listener or handler that is really installed.
- The check at the write is still there, and no path goes around it.
- Nothing that is owed hangs on a view, a callback or memory.
- The tests run the installed setup. A test of a ranking proves nothing about two writes that compete.
- It leaves out queues, registries and hooks that nobody needs yet.

When a developer pushes back, compare the answers, not the class diagrams. If the plain version gives every answer in the design, also when something fails, take it and correct the design entry. If it drops one, name that one.

## Watch for
- **Look-alikes.** Chain of Responsibility looks for who takes a request. Strategy picks how a known job is done. State changes the answer as the object itself moves on. Observer tells, while Mediator decides and orders.
- **Combinations.** An iterator can drive a visitor, a command can hold a memento, and a template method can call a strategy. That works while each effect and each walk has one owner.
- **A pattern that outlives its reason.** Go back to the plain way. First give stored requests, old records and outside subclasses a way out.
- **A path around the shared check.** Get the path fixed. If the owner wants what it does, change the design first.

## Example
A shop redesigns how an order is canceled.
- Website, phone desk and e-mail link share one cancel operation. It takes the order, the revision that the customer saw, and a request key. It runs at once, so it isn't a Command.
- The refund is owed. A task is saved with the cancellation, and one worker carries it out. It isn't an Observer.
- Screens in the warehouse open and close. They observe a stock summary with a version. A failed screen doesn't touch the cancellation.
- The freed item goes to the customer who has waited longest. That is one rule, so it is one function.
- An order has five states with simple conditions. The design holds the table, and the code may hold one too.

Only the screens need a pattern. A nightly batch of selected cancellations would need a Command. A second live rule for the freed item would need a Strategy.

## Done when
- Each pattern in the design has a named change, a promise, a cost, and something that would remove it.
- The promises are in the design entries, without a word about files or classes.
- Each effect has one owner, and nothing that is owed depends on a view.
- The owner has seen the plain way beside the pattern wherever the choice changes something for people.

## Then open
- `cache/objects/which_one_fits_when_an_object_pattern_earns_its_place.md`: Strategy, Observer or Mediator beside plain code.
- `cache/objects/creational.md`: who chooses and makes the objects.
- `cache/objects/structural.md`: a call has to be translated, wrapped or guarded.
- `cache/describing/state_machines.md`: a life cycle has to be worked out, with its table, its time limits and events that cross.
- `cache/failure/integration.md`: the change has to reach another system.
