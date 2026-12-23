# Which one fits: How should the application create its objects?

Purpose
- Pick the smallest way to create objects that still keeps them compatible, complete and clearly owned

Use it when
- Somebody has to decide where the program chooses an object, and when that object is ready to use
- A plan adds a factory, a builder or a registry
- Two objects that are each right give a wrong result together
- The same choice or the same assembly steps are repeated in several places
- The input for an object arrives in stages, and something could use the object too early

The options
- **Plain constructors with dependency injection**: the setup code at the entry point, the composition root, creates the objects and passes them in. When an object has to start later, it passes in a function that makes one
- **Factory Method**: a base class, the Creator, runs a workflow and calls its own creation method. A subclass overrides that method, and so picks one product (the object that gets created)
- **Abstract Factory**: one factory supplies a family, which is a set of products that have to work together. Each kind of product that callers expect is a role
- **Builder**: a Director runs one construction procedure through a builder's operations. Each builder turns the same steps into another finished form
- Two neighbors answer other questions, and each has its own plain way. Prototype copies a configured object. The plain way passes fixed settings to a constructor. Singleton gives code one instance that it can find without being handed it. The plain way creates one object in setup and passes it around

Ask first
- Follow one real call, from its input to the first use of the object. Name the hard part: choosing one product in an existing workflow, keeping several products compatible, or doing the same construction work for different results. If none of them is hard, the plain way is enough
- Look at recent changes to see what really varies, and what varies together
- Settle the lifetime before the mechanism: when the object starts, who shares it, and who closes it. If a missing part has to show at startup, check the configuration before the first job, even when the object itself is created later. If creation needs facts from one request, say what happens when it fails there

| Ask | If the answer is | It points to |
| --- | --- | --- |
| What had to change the last time a kind of object was added? | One value, such as a price or a duration | One class, and a table of values |
| | The same checks were copied to get a different object | Put the workflow in one place and pass the object in. Then ask whether an inherited extension point already picks it |
| Who controls the variants, and who starts the job? | One application controls both | Pass the object in, or look up a function that makes it |
| | A framework runs subclasses that others maintain, through a stable workflow | Factory Method, for that one creation step. Every product has to keep the same contract |
| What happens when two products that are each valid are used together? | Nothing. They are independent, or one accepts a neutral value | Pass them in separately |
| | The result looks valid, but it names the wrong place, version or channel | Choose once, and check the combination |
| When do callers need the products of one set? | Always together, and the set is small | A checked pair, passed in as one value. When only one provider has a capability, supply it separately |
| | At different times, under one choice | Two maker functions bound to the same version, or an Abstract Factory. Take the interface that the real suppliers and callers need |
| Is the complete input there at once, and can it prove where it ends? | Yes, as one checked value | Constructors, or one plain function for each output |
| | It comes in stages, there is real work between them, and it can stop early | Builder when there are several finished forms. For one form, a private draft with a finish step that checks it |
| What may be used when one output fails after another is ready? | Only the complete set | Hold everything back until all of it is checked. This holds for every option |
| | Each one is useful alone | Give each its own completion, permission and cleanup |
| Which older inputs must still work after the configuration changes? | An earlier version can still arrive, or be retried | Keep the products that match it. Refuse an unknown version before it replaces anything |
| Can each separately supplied step show which version it used? | Yes | Pass the verified version along, and check it in each step |
| | No | Treat the combination as unverified. A local factory can't prove it |

Where each one works best

| What is changing | The smallest way that works | What earns more |
| --- | --- | --- |
| Known fields, or one fixed collaborator (an object that another one keeps and uses) | A constructor with named arguments. Values that vary under one rule go in a table | A real second variant that needs a different product, and a reason to choose while the program runs. Try a passed function first |
| One product in a stable workflow | Pass the product, or a function that makes it, into one shared operation | **Factory Method**, when a framework or a separately maintained extension already supplies the subclasses |
| Several products with a compatibility rule | Choose once from a known key. Pass a checked pair, or two makers bound to the same version | **Abstract Factory**, when callers need one stable interface across families that are supplied independently |
| Construction steps that several outputs repeat | Check and order the complete input once. Use one plain function for each output | **Builder**, when the shared steps do real work, such as ordering or late checks, and drive more than one finished form |
| Input that arrives in stages, for one fixed result | Collect a private draft. Finish it through one operation that checks whether it is complete | A step builder, which offers only the legal next steps, when steps keep getting left out |

- Plain constructors stop fitting when every variant puts its objects together by itself, and the choice spreads over several entry points. They also don't fit when a framework finds its extensions through subclasses, and its callers can't all change at once
- Factory Method is a bad fit when one team maintains a few variants. A function that is passed in makes the same choice with fewer places to look. It is wrong when the variants only differ in values
- Abstract Factory is a bad fit when new required roles keep coming, because each one changes every family. It is more than you need when the products are always used together
- Builder is a bad fit when each output is a small transformation of one complete record. Chained setters are no reason for it. They make options readable, but they don't say when the object is complete

One shop, four answers:
- The shop has one complete address. It creates the shipping label with one call
- A carrier's plug-in interface expects a subclass that prints labels. That is a case for Factory Method
- The label and the scanner have to use the same code format. They are a family, however simple the label is
- Three label layouts come from the same complete record. Three plain functions do it. Several formats alone are no case for Builder

What each one costs

| | Plain constructors and injection | Factory Method | Abstract Factory | Builder |
| --- | --- | --- | --- | --- |
| Later changes | The code that picks grows with every variant | A change to the base reaches every subclass | A new family stays local. A new required role reaches every family | A new output stays local. A new shared step reaches every builder |
| Tests | Pass in a stand-in. Also run the real entry point, or a wrong setup stays hidden | Run the base workflow through every Creator. A test of the product alone misses mistakes in setup and registration | Right pairs, pairs crossed on purpose, two overlapping runs, and the real version of the input | Order, completeness, the fields of each output, an aborted build, and an old result after the builder is used again |
| Speed and memory | Early setup can do unused work. Late setup moves the cost to the first use | Calling the creation method again can repeat an expensive setup | One choice saves repeated picking. Opening products that nobody uses wastes work | Streaming can hold less at once. Buffering every step can hold more |
| Lifetime | Visible in setup. Shared objects that can change let runs disturb each other | Open until the contract says whether the product is fresh or shared, and who closes it. An override can change that | A factory for each run keeps the runs apart. A global setting that can change mixes them | Each overlapping build needs its own draft. The finished product lives on its own |
| Security and privacy | The list of dependencies is visible. Give each object only the access it needs | An extension that can replace the whole workflow needs checks on what goes in and what comes out | Names and types can match while the meanings differ | Build each output on the server, with only its permitted fields. Test the fields and the access separately |
| Failure | Refuse a wrong setup before work starts. Release what the failed attempt opened | A creation method that runs before the Creator is ready sees half of its setup | When the second product fails, hold back the pair and release what this attempt opened | Keep unfinished work private, and drop it on failure |
| Time and team | The least to write. Count the repeated edits to the code that picks | More classes. Cheap when a framework already finds the extensions | Registration, compatibility and lifetimes have to be defined | More steps and conditions to learn. It pays off when the outputs repeat a long procedure |

What combines, and what clashes
- Injection is no rival of the others. It can pass in a finished product, a maker function, a factory or a builder. The setup code at the entry point makes the concrete choices
- A Factory Method can supply one product of a family, or a whole checked pair
- A Director can take its parts from a factory. The construction procedure still decides when the output is complete
- Clash: a job picks the right family, and a subclass supplies one product from another version. Give the choice one owner, and pass its products down
- Clash: a builder returns its own buffer, and the next build changes the earlier result. Hand out an independent value
- Clash: a global "current" setting sits under a family that was picked for one run. Two runs mix. Bind the choice to the run
- A local factory only governs its own products. When the next step runs in another system, send the verified version along and check it there

What would change the answer

| You started with | Look again when | The next design still has to prove |
| --- | --- | --- |
| Plain constructors and injection | An extension interface that you have to support picks through a subclass, a mismatch becomes a real problem, or several outputs repeat real staged work | The same normal calls and the same refusals. Try a passed function, a checked pair or a complete input before a new protocol |
| Factory Method | All callers come under one team and no supported extension uses the creation method, or the variants only change values | The public behavior of the workflow. Old extensions keep working until they have moved |
| Abstract Factory | The inputs arrive in one shared form, one product really serves them all, or a plain pair supplies the roles with less setup | Every earlier input keeps its verified meaning. After a wrong pairing is corrected, results that already went out get checked too |
| Builder | One finished form is left, the complete input becomes available at once, or a new need breaks the shared sequence | Readiness, permitted fields and ownership. Late input fails, and earlier results stay usable |

- Two options can behave the same on every good and bad input. Then the extension interface that the team already has to support decides
- A published extension interface, or two suppliers with their own release dates, can earn the structure earlier. A vague plan for a second variant can't. Building for it takes time now, holds up other work, and has to be carried along
- Size doesn't decide. A large application still has small creation decisions, and a small team can inherit an extension point that it has to support

Then open
- `cache/objects/creational.md`: for the architect, what each pattern changes in a design and what to ask of a plan
- `cache/objects/factory_method.md`: for the developer, one product, picked by a subclass
- `cache/objects/abstract_factory.md`: for the developer, several products that have to match
- `cache/objects/builder.md`: for the developer, one procedure with several finished forms, or input in stages
- `cache/objects/prototype.md`: for the developer, a start from a copy of a configured object
- `cache/objects/singleton.md`: for the developer, one instance that code has to find by itself
- The plain way needs no skill of its own. Open `cache/dependencies/hexagonal.md` when the design puts ports and adapters around the rules. There, one place at the edge creates and connects everything
