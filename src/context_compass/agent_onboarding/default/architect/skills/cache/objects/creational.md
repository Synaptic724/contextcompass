# Creational patterns: design version

Purpose
- Settle what the design promises about how objects come to exist, and leave the mechanism to the code when no promise depends on it

Use it when
- A plan or an owner names Factory Method, Abstract Factory, Builder, Prototype or Singleton
- Two parts are each right, and together they can give a wrong result
- Others will add variants to this part
- Somebody says that there may only be one of something
- People start from a saved example, or several outputs come from the same facts

## Don't use it when
- The variants only differ in values. Keep them as data, with one kind of object
- The caller knows which object it needs, and has every input at once. A plain constructor says it best
- There is one variant, and a second is only an idea. The second may have the same format with other meanings, or another route with the same contract. A hierarchy that is built now then varies in the wrong place
- No promise depends on it, and nobody outside the code could notice a difference. The developer chooses, and the design stays silent

Go ahead early in these cases:
- Two versions that don't fit together are already needed for the release, and the shape of both is known
- Others will build on the extension point. They go on using the old one, so a later change is expensive
- Two places hold the same rule that must never break. Give it one home now. While you wait for a third copy, the two can disagree

## Ask first

| Ask the owner | What the answer decides |
| --- | --- |
| What changed the last time you added a new kind? | Only values: a table. The same checks copied: one workflow that gets the varying object passed in |
| Who adds new kinds? Only this team, or others on their own schedule? | When others do, the extension point is a promise to them |
| Can two things that each look right be wrong together? What goes wrong then? | If so, a compatibility rule belongs in the design |
| When is it complete, and how do you know? | The rule for readiness |
| If one half is ready and the other half fails, what may go out? | Hold back everything, or let each half stand alone |
| Who reads each output, and what must they never see? | The fields of each output |
| When someone starts from a saved example, which changes stay in their copy? | What a copy owns, and what it shares |
| Must there be only one in this program, or only one for everybody? | In this program: share one object. For everybody: a rule at the shared resource, such as the database |
| Which older versions can still arrive, or be tried again? | They keep the meaning they had |
| When should a wrong setting show up? | At the start: check it before any work. At the first use: say what happens then |

## What it costs

| | Gets cheaper | Gets more expensive | Also count |
| --- | --- | --- | --- |
| Plain assembly in one place | The first version. Every choice is visible | Many independent variants. Each one edits the same code that picks | A test that passes in a stand-in can't see a wrong setup |
| Factory Method | One more variant in the same workflow | A change to the workflow. It reaches every variant, and each one needs its tests again | More classes to follow for one choice |
| Abstract Factory | One more family with the same roles | One more required role. Every family has to supply it | Registration, the compatibility check, and a lifetime for each product |
| Builder | One more output from the same steps | One more shared step. Every output has to handle it | The rules for readiness. Buffers can raise the use of memory |
| Prototype | Starting from a rich, configured example | Each new field that can change. Somebody has to decide what a copy does with it | Memory for the copies, and a plan for old saved examples |
| Singleton | Getting the object from anywhere | A change of scope or lifetime. It reaches every place that uses it | Hidden dependencies, tests that disturb each other, and one lock for all |

- The direction follows from how each pattern works. The size depends on the code. Count how much code and how many tests such a change touches
- Choose for speed only after you measured both ways under the same load
- None of them makes a system handle more load by itself. Stores, workers and outside services keep their own limits
- None of them protects data. Limit and log the access at the place where it really happens

## How it shapes the parts
- Concrete choices live in the composition root, the setup code at the entry point that creates the objects and connects them. The parts get what they need, and don't choose it
- Every choice gets fixed at some moment: in the code, at the start, for each run or for each call. The place that chooses needs the facts for it. A connection pool is known at the start, and a file's format is known for that run
- When you move a choice, the failure moves with it. A setting that is checked at the start stops the start. An object that is chosen at its first use fails in the middle of a job
- Every object has a scope, inside which it is shared on purpose. Fixed definitions can serve the whole process. A draft belongs to one run, and a transaction to one write
- Every open resource has one owner who closes it, also when creation stops halfway. Everybody else borrows it
- Each object gets only the data that it needs. A formatter gets the text to show, and not the whole customer record
- A dependency-injection container settles none of this. Look at which object it supplies, when that gets chosen, and who else gets the same one
- Created is not accepted. A new order can be valid and still be refused, because someone else took the last item. Write down both promises
- Behind each pattern is a promise, and that belongs in the design. The pattern itself belongs there only when somebody outside the code relies on it. Each entry below says when that is

### Factory Method
- Decides: which one product a subclass supplies inside the fixed workflow of its base class, the Creator
- Fits when: a framework or a published base class already runs subclasses, and exactly one product varies
- The plain way: one shared operation gets the finished product, or a function that makes it
- The promise: every variant passes the same checks, and an empty result means the same everywhere
- The pattern itself is a promise only when others write subclasses. Then the creation method, its default and the product's contract belong in the design. Ending them needs a decision and a plan for the move. When all subclasses are private, it is only code
- It can't pick the variant. Something at the edge still has to know the kind of input

### Abstract Factory
- Decides: which implementations of several roles belong together. A role is one kind of product that callers expect, and a family is one matching set
- Fits when: the roles are stable, and families come from independent suppliers, or callers need the products at different times under one choice
- The plain way: choose once, check the pair, and pass it in as one value
- The promise: products that are used together belong to the same family. This belongs in the design, whatever the code does
- The pattern itself is a promise when others supply families. A new family fits in without a change. A new required role is a new demand on every supplier
- It can't prove which version an input has, or which version another system used. A corrected pairing doesn't repair the results that already went out

### Builder
- Decides: which finished form comes out of the same construction steps. The Director runs the steps, and each builder turns them into its own form
- Fits when: a long shared procedure, with real work between its steps, drives several outputs
- The plain way: check and order the complete input once, then use one plain function for each output. For one result that arrives in stages, use a private draft with a finish step that checks it
- The promise: when a result counts as complete, which fields each output has, and that a finished result never changes. These hold with the pattern and without it
- The pattern itself is a promise only when callers feed the steps themselves
- It can't say that a result was sent or printed, or that a fact in it is still true. Those have their own outcomes and checks

### Prototype
- Decides: which configured example gets copied, and what the copy owns
- Fits when: people reuse a rich arrangement with connected parts, and pick it while the program runs
- The plain way: fixed settings and a constructor. It wins when a few values describe the starting point
- The promise: which changes stay in the copy, and what a copy never takes along, such as an identity, personal data or an open connection
- The pattern itself is a promise when saved examples outlive the code. Old ones have to stay readable
- It can't translate. A reference that is copied to another place can mean something else there

### Singleton
- Decides: where there is exactly one, and that code finds it without being handed it
- Fits when: an interface that you can't change calls back with nothing passed in, and needs the same object every time
- The plain way: create one object at the edge, and pass it to everyone who needs it. That shares it just as well
- The promise: exactly one inside a named scope, such as one process
- The pattern itself is always a promise once independent code uses the global access. Taking it away changes the design
- It can't guard something that several processes share. That rule lives at the shared resource

## Rules

- The coding versions have these rules in the same words, so that you and the developer can argue about them

| Pattern | Rule | Why |
| --- | --- | --- |
| Factory Method | Override only the creation step. The shared workflow keeps the checks and the failure handling | One place decides what gets refused |
| | Every product keeps the same contract: the same shape, the same failures, and the same meaning of an empty result | The workflow can use any product without asking which one it has |
| | Choose the Creator in one place, where the kind of input is known | The pattern doesn't make this choice. It only moves what gets chosen |
| | Treat a default creation method as a promise | Subclasses that don't override it rely on it |
| Abstract Factory | Select the family once for a run, and use that selection for every product | A setting can change between two choices |
| | Check that the products mean the same thing, not only that their types fit | Two texts can have the same type and mean different things |
| | Find out which version the input has before you select the family | A matching set says nothing about the input |
| | Group only products that have a real compatibility rule | Products that change for their own reasons pull every family along |
| | A new role needs real handling in every family | A placeholder that reports success breaks the promise for that family |
| Builder | Say what makes the product ready, and refuse to finish before that | An unfinished result looks like a small finished one |
| | Build each output with only the fields that its reader may see | A field that is hidden after sending was still sent |
| | The finished product owns its data. The next build can't change it | The builder goes on to the next build, and its buffer changes |
| Prototype | Write the copy policy first. Say for each part what the copy gets | "Copy" means something else for a value, a list, a shared part, an identity and a connection |
| | Copy from a draft, never from a live or published object | A live object carries an identity, real commitments and personal data |
| | Validate the copy before anyone relies on it | The rules may have changed since the example was saved |
| Singleton | Name the scope in which there is exactly one | Another process, or a second loaded copy of the class, has its own instance |
| | Put a guarantee across processes at the shared resource | A lock inside one process only orders the calls of that process |
| | Keep nothing in the instance that belongs to a narrower scope, such as the current user or store | The lock orders the calls, but the last one still decides what all the others get |

## Steps
1. Follow one real caller, from its input to the first use of the object. Class names are a clue and no proof
2. Write down which choices vary, where their facts are known, and how long they stay valid. Past changes that touched the same files show this better than names
3. Ask what goes wrong when the wrong two results come together. When nothing does, there is no family
4. Write the promises before you name a pattern: the contract, what has to match, what complete means, what a copy owns, and where there is only one
5. Take the smallest design that keeps these promises. Put the pattern beside it, and ask which kind of change each one makes cheap
6. Say when each choice gets fixed, who owns each object, and what callers get when creation stops halfway
7. Record the choice, what was turned down, and what would reverse it

## What to write in the design

In the design entry of the part, without class names:
- What gets created, and what callers can rely on: inputs, results, failures and lifetime
- What has to match: "One quote uses a rate table and a zone map of the same version"
- What complete means, and what goes out until then: "The route is shown when every stop has arrived. Until then, the last complete route stays"
- What each output contains, and who may read it
- What a copy owns, and what it never takes along
- The scope of anything that exists once
- Which older versions still work, and what they mean
- When others extend the part: the extension point, its default, and how it would be ended
- Leave out the pattern's name when nobody outside the code relies on it. When somebody does, name it here. The project manager copies the name to the design ticket, and that opens the developer's skill

In the HLD or the SDD, with the reasons:
- The options, the choice, and what would reverse it

## What to look for in a plan

Ask of every plan:
- What is the smallest way that keeps the same promises, and why isn't it enough?
- Does the second variant exist today, or is it agreed?
- Is the choice made once, in a place that has the facts?
- What does the caller get when creation stops halfway, and who closes what was opened?
- Does one test start at the real entry point, with the real configuration?
- In a restructuring, do the behavior and the meaning of each error stay the same?

Answer a pushback by the promises:
- When a developer brings a plainer way that keeps the same promises, take it, unless others already rely on the pattern. The promises in the design entry stay. If the entry names the pattern, take the name out

| Pattern | Ask | A bad sign |
| --- | --- | --- |
| Factory Method | Who writes the subclasses? Which checks stay in the base? What happens to a file in the wrong format? | A subclass replaces the whole workflow. The subclasses only differ in a constant. The base constructor calls the creation method |
| Abstract Factory | What does a crossed pair do, and which test crosses one on purpose? Does anyone need one product without the other? What does a new role mean for each family? | The factory also hands out a clock or a repository. A "current" setting is read once for each product |
| Builder | How does the input prove that it is complete? Which fields does each output have? Is an old result safe during the next build? | The Director asks which builder it has. Setters write into an object that others already see. Only the number of rows is checked |
| Prototype | Where is the list of what is copied, shared, passed in and left out? What gives the copy its identity? What if the example changes during the copy? | A live record is copied. A general deep copy takes an object with open connections |
| Singleton | Which contract demands global access? How many processes run? What does the object hold? What happens after a failed creation? | It holds the current user or store. It is the answer to "never two at the same time" |

## Watch for
- A pattern's name with no promise behind it. Ask what would break without it
- The word "factory". In domain-driven design it is the job of building one whole, valid domain object. In daily speech it is any code that supplies a product. It is Factory Method only when subclasses override a creation step
- A registry or a factory that looks central, while each call picks again. Ten places that each choose can still mix families
- Two patterns that undo each other. A Singleton with a changing "current store" breaks a family that was chosen for one run. A copied object with a half-finished builder inside is neither ready nor a clean start, unless the copy policy says how to go on
- The Rule of Three used as a law. A third copy is a reason to ask why the three are alike. Three objects with different values need a table. Three workflows that only start the same way may part again
- A passed-in function that does the work is a Strategy. One that makes the object is a factory. Look at what comes back
- Tests of a factory as proof of a business rule. They show that the right objects are connected. That nobody sells the last item twice needs a test on the real store
- A design for two systems that rests on one local factory. The version has to travel with the data, and each side has to check it

## Example
- The need: a parcel service computes a price from a rate table and a zone map. The carrier sends new versions of both. Rates of version 7 with zones of version 6 give a price that looks right and is wrong
- The design entry: "One quote uses a rate table and a zone map of the same version. A quote for an older version can be computed again with that version. An unknown version is refused, and the last good one stays in use"
- The plan: an Abstract Factory, with one factory class for each version
- The questions: Does anyone need the zones without the rates? No. Does another carrier supply its own pair? No. Do the versions calculate differently? No, only their values differ
- The answer: one function loads both tables, checks that the versions match, and returns them as one value. The plan changes, and the design entry stays
- What would reverse it: a carrier with its own way to calculate, or a preview that needs the zones now and the rates later

## Done when
- Every promise about creation is in the design entry, in words that the owner understands
- The plain way was put beside the pattern, and the reasons and what would reverse them are written down
- Every extension point that others use is named as a promise. The other mechanisms are left to the developer
- Every shared or open object has a scope and an owner
- No rule for several processes rests on an object in one of them

## Then open
- `cache/objects/which_one_fits_creating_objects.md`: the choice between the plain way, Factory Method, Abstract Factory and Builder is still open
- `subjects/patterns.md`: patterns in general, and when one earns its place
- `subjects/contracts_between_parts.md`: the matching products live in separate parts or systems
- `subjects/rules_that_must_never_break.md`: there may only be one at a time, for everybody
- `subjects/changing_what_exists.md`: you end an extension point or a global access that others use
- `cache/extension/microkernel.md`: others will add whole extensions
- `cache/dependencies/hexagonal.md`: where the concrete choices live in a whole application
