# objects: how objects are created, joined and varied

For the developer. Open one of these, not all of them.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/objects/which_one_fits_adding_behavior_around_an_object.md` (2,794 tokens)
  - Choose between direct code, a Decorator, a Proxy, an Adapter and a subclass, when something has to happen around an existing call.
  - Open it when: A call needs something around it: a translation, a record, a check, a delayed load or a framework hook; or a plan has a wrapper in it, and nobody has said which job it does; or several callers repeat the same step before or after the same call; or someone wants to put a cache, a counter or a journal in front of an operation that others rely on.
- `agent_onboarding/default/general/skills/cache/objects/which_one_fits_creating_objects.md` (3,332 tokens)
  - Pick the smallest way to create objects that still keeps them compatible, complete and clearly owned.
  - Open it when: Somebody has to decide where the program chooses an object, and when that object is ready to use; or a plan adds a factory, a builder or a registry; or two objects that are each right give a wrong result together; or the same choice or the same assembly steps are repeated in several places; or the input for an object arrives in stages, and something could use the object too early.
- `agent_onboarding/default/general/skills/cache/objects/which_one_fits_when_an_object_pattern_earns_its_place.md` (3,121 tokens)
  - Decide whether Strategy, Observer or Mediator pays for its extra parts, or whether a function, a table or a direct call does the same job.
  - Open it when: A design or a plan adds an interface, a subscription or a coordinator, and nobody has said yet which change it makes easier; or several callers carry a copy of the same choice between rules; or the code that makes a change keeps a growing list of views to tell; or controls clear, refresh or enable each other, and the order keeps going wrong.

## Then: how it's done

- `abstract_factory.md` (2,892 tokens): Abstract Factory: coding version
  - Give callers products that really belong together, from one choice that holds for the whole run.
  - Open it when: Two created objects (products) are each right, give a wrong result together, and are needed at different times; or families, the sets of products that belong together, come from independent suppliers, and the kinds of products in a set stay the same; or the same conditional picks a writer here and a reader there; or several files always change together when a provider or a format changes; or you add a family or a product to a factory that exists.
- `adapter.md` (2,570 tokens): Adapter: coding version
  - Make an existing component meet the contract that your callers use, without changing what a result means.
  - Open it when: Several callers need the same translation of a supplier's replies, and the translation carries meaning, not only names; or callers branch on a supplier's codes, each in its own way; or every change at the supplier edits screens, jobs and handlers together; or a second supplier does the same job with other fields or another order of calls; or replies have the right shape but belong to the wrong site or account.
- `bridge.md` (2,119 tokens): Bridge: coding version
  - Give two kinds of change their own code when both keep happening, so that one change doesn't edit a class for every pair.
  - Open it when: Two choices meet in the same classes, such as what a document shows and how it's written out, and real changes have hit each of them on its own; or class names are pairs, such as `ReceiptScreen`, `ReceiptLabel` and `PickingListScreen`; or branches on the kind of view sit inside branches on the device; or a change in one output package edits every view.
- `builder.md` (2,786 tokens): Builder: coding version
  - Turn one construction procedure into several finished forms, and never let an unfinished one out.
  - Open it when: Several outputs repeat the same collecting, checking and ordering, with real work between the steps; or input arrives in stages, and it can stop before the end; or other code can see an object before it is complete.
- `chain_of_responsibility.md` (2,218 tokens): Chain of Responsibility: coding version
  - Build a chain in which each handler says for itself whether a request is its own, and in which a refusal never slides on to the wrong handler.
  - Open it when: The sender can't tell which of several handlers owns a request, and each handler can recognize its own; or an old and a new system run side by side during a changeover, and each one knows only its own requests; or several callers carry a copy of the same ordered "is it yours?" checks.
- `command.md` (2,396 tokens): Command: coding version
  - Turn a request into something that can wait, be repeated or be undone, without acting on the wrong facts when it finally runs.
  - Open it when: A request gets a life of its own: someone confirms it now, and it runs later, in a batch or from a queue; or a delayed callback reads form values that may have changed in the meantime; or several independent callers carry copies of the code that carries out the same action; or a local edit needs undo, or a history has to keep the original request.
- `composite.md` (2,302 tokens): Composite: coding version
  - Give one operation to a single thing and to a group of things, with agreed rules for combining results and for changing the groups.
  - Open it when: Callers keep doing the same meaningful thing to one item, to a group, and to a group of groups; or several places branch on `is_group`, or each has its own recursive loop; or a change in how a group adds up edits every caller.
- `decorator.md` (2,505 tokens): Decorator: coding version
  - Add an optional responsibility around a call, while callers keep the same operation and can still rely on what it promises.
  - Open it when: Optional additions, such as a record, a timer or a label, are chosen per object across several implementations of the same operation; or the same addition is copied into subclasses, such as `RecordedMailQuoter` and `RecordedVanQuoter`; or different callers need different combinations of the same additions.
- `facade.md` (2,201 tokens): Facade: coding version
  - Give callers one entry point for a common use of several parts, with a result that is honest about what it checked.
  - Open it when: Several callers repeat the same calls to the same parts, and mean the same thing by the result; or two screens show different versions of the same thing, because each one puts it together itself; or files change together whenever the way to put the result together changes.
- `factory_method.md` (2,784 tokens): Factory Method: coding version
  - Let a subclass choose one product, while one shared workflow keeps every check and every refusal.
  - Open it when: A framework or a published base class already runs subclasses, and a new variant needs another object at one step; or others write or maintain the subclasses, and their variants have to pass the same checks as yours; or you add, change or remove a creation method that subclasses override.
- `flyweight.md` (2,063 tokens): Flyweight: coding version
  - Cut memory when very many things repeat the same heavy data, without mixing up the things themselves.
  - Open it when: A measurement shows that most of the memory holds many copies of a few heavy values that never change; or a screen shows thousands of things that use a small, stable set of shapes, styles or images; or something is shared already, and drawing code writes a position or a "selected" flag into it.
- `interpreter.md` (1,975 tokens): Interpreter: coding version
  - Build a small language for searches or rules in which every valid sentence has one meaning, and everything else is refused.
  - Open it when: People combine named conditions with and, or, not and parentheses, and they want to save and reuse them; or the fixed controls can't express the combinations that people already need; or several callers carry copies of the code that handles the same operators.
- `iterator.md` (2,019 tokens): Iterator: coding version
  - Let callers walk the same collection independently, and make it clear what a finished walk has covered when the collection changes.
  - Open it when: Two callers walk the same data at their own pace, and one must not move the other's position; or the data can change during a walk, and someone relies on having seen all of it; or a walk has to stop and resume, or it covers more data than you want in memory; or callers reach into the storage, or repeat the same index arithmetic.
- `mediator.md` (1,979 tokens): Mediator: coding version
  - Give the reactions between parts one home, without turning that home into the place for every rule.
  - Open it when: Several parts that are reused separately react to each other, and the rules for those reactions keep changing; or the same rule, such as "clear the old choice before the new list appears", sits in two or three controls; or a control reads its neighbors to work around the order in which they update.
- `memento.md` (2,175 tokens): Memento: coding version
  - Give an object undo for edits that change several values together, without opening its inside to the code that keeps the history.
  - Open it when: One edit changes several values that only make sense together, and people expect to take it back; or history code reaches into an object's fields to rebuild an old state.
- `observer.md` (2,356 tokens): Observer: coding version
  - Tell interested parts about a change while they come and go, without letting them decide whether the change succeeds, and without losing work that someone is owed.
  - Open it when: Views or listeners open and close independently of the thing they watch; or the code that makes a change keeps a growing list of parts to call, and has to track which ones are open.
- `prototype.md` (2,405 tokens): Prototype: coding version
  - Copy a configured object so that each copy is independent exactly where it has to be.
  - Open it when: People pick a saved, configured example while the program runs, and start from it; or an edit in one copy shows up in another; or the same long constructor sequence is repeated to rebuild one rich arrangement; or you write or change code that clones an object with nested parts.
- `proxy.md` (2,652 tokens): Proxy: coding version
  - Control when, how or whether callers reach an object, without letting its answers claim more than they can prove.
  - Open it when: Several callers reach the same thing, and each repeats the permission, loading or connection logic in its own way; or permission can change while an answer is on its way; or a load is costly, and many callers never need it; or the real object is on another machine, and its failures have to become named outcomes.
- `singleton.md` (2,775 tokens): Singleton: coding version
  - Use one globally found instance only where a contract demands it, and share objects in a plainer way everywhere else.
  - Open it when: An interface that you can't change calls your code without passing anything in, and every call has to see the same object; or you find a global accessor, such as `instance()` or `current`, and have to change it or take it out; or a plan says "only one", and it isn't clear whether that means one object, or one at a time for everybody.
- `state.md` (2,165 tokens): State: coding version
  - Make one object answer the same calls differently as it moves through its life cycle, with every allowed and every refused step in one visible place.
  - Open it when: Several operations repeat a switch on the same status field, and the cases need different data or change on their own; or the same action is allowed on one way in and refused on another.
- `strategy.md` (1,954 tokens): Strategy: coding version
  - Swap the algorithm behind a decision, while the decision keeps its meaning for every caller.
  - Open it when: Two or more live rules calculate the answer differently, from the same inputs and with the same meaning of the result; or the same switch on a mode is copied into several callers; or one of the rules needs tests of its own, or a setup of its own that has to be checked.
- `template_method.md` (1,857 tokens): Template Method: coding version
  - Keep one fixed sequence and its checks in one place, while subclasses fill in the steps that differ.
  - Open it when: A framework already expects subclasses, and all of them have to follow the same steps; or releases keep fixing the same order in workflows that are otherwise separate; or subclasses copy the whole public operation to change one step of it.
- `visitor.md` (1,701 tokens): Visitor: coding version
  - Add operations over a stable set of types without editing the types, and without leaving one of them out.
  - Open it when: New reports, exports or checks keep coming, and each one has to cover the same few types; or every new operation means an edit in each of those classes; or an operation once ignored a new type, and nobody noticed.
