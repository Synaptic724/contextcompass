# objects: how objects are created, joined and varied

For the architect. Open one of these, not all of them.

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

- `behavioral.md` (5,506 tokens): Behavioral patterns: design version
  - Decide which of these patterns a design needs, what each one changes in the promises of a part, and what to ask of a plan that uses one.
  - Open it when: One thing in a collaboration has to vary on its own, and you can name it: the rule, the listener, the moment, the order, the stage or the operation; or an owner or a plan names Chain of Responsibility, Command, Interpreter, Iterator, Mediator, Memento, Observer, State, Strategy, Template Method or Visitor; or the same kind of change touches several files every time; or a developer says that a pattern in the design doesn't pay.
- `creational.md` (4,894 tokens): Creational patterns: design version
  - Settle what the design promises about how objects come to exist, and leave the mechanism to the code when no promise depends on it.
  - Open it when: A plan or an owner names Factory Method, Abstract Factory, Builder, Prototype or Singleton; or two parts are each right, and together they can give a wrong result; or others will add variants to this part; or somebody says that there may only be one of something; or people start from a saved example, or several outputs come from the same facts.
- `structural.md` (4,325 tokens): Structural patterns: design version
  - Decide when an arrangement of objects belongs in the design, which promise it changes, and what to ask of a plan that uses one.
  - Open it when: A plan puts something between a caller and the part that does the work: a translator, a wrapper, a stand-in, a front door or a shared pool; or a cache, a journal, a permission check or a delayed load is about to be added to an operation that others rely on; or the same translation, assembly or check sits in several places, and the copies have started to differ; or a developer shows that a supplier, a device or a group of items can't keep what the design promises.

## What only the developer has

`abstract_factory`, `adapter`, `bridge`, `builder`, `chain_of_responsibility`, `command`, `composite`, `decorator`, `facade`, `factory_method`, `flyweight`, `interpreter`, `iterator`, `mediator`, `memento`, `observer`, `prototype`, `proxy`, `singleton`, `state`, `strategy`, `template_method`, `visitor`.

The developer chooses among these. When a promise depends on one, name it in the design entry, with the promise it keeps. The developer then opens the skill for it.
