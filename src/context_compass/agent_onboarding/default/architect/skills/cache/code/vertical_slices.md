# Vertical slices: design version

Purpose
- Group the code by request, so that a feature change stays in one place, and the few rules that requests share have one home and one owner.

Use it when
- Most of the changes that are coming are about one feature each, from its screen to its query
- The system answers many different requests, each with modest rules of its own
- One team makes a change from end to end
- The design entry, the ticket or the `code` setting names vertical slices
- In an existing system, every feature change crosses the same crowded packages

## Don't use it when
- The program is small enough to read in one go. One function with its query for each request, plus a shared guard, is enough.
- Every screen is the same kind of create, read, update and delete form over a few records. Plain layers, or the framework's own way, are simpler.
- Storage or screen technology changes often. Every such change reaches every slice. Layers contain it.
- Nearly every request shares the same deep rules. Put a domain model in the middle first. Slices can still group the requests around it.
- Nobody on the team notices when the code for one request does too much. The style depends on steady refactoring. Without it, rules get copied.
- The owner needs a separate release, restart or scaling. Slices run together. A slice is not a service.
- If `code` is `locked` to slices and one of these is true, say so once, with the reason. The owner decides.

## Ask first

| Ask the owner | What the answer decides |
| --- | --- |
| What do people, nightly jobs and other systems ask this system to do? In their own words. | The slice list. Jobs and incoming messages are on it too. When they are forgotten, every screen keeps a rule and a job walks around it |
| What are the next five changes that you expect? | Mostly one feature each: slices fit. Mostly one rule or one technology for everything: layers, or a shared domain model |
| When staff do this for a customer, is the result any different? | The same result: one slice, and the difference is a permission. A different result: two slices |
| These two rules look the same. Do you mean the same thing by them? Who decides each one? If only one changed, which promise would break? | Whether the rule is shared. See the sharing test |
| If the second half of this fails, what should the person still have? | What they had before: one slice with one commit. The first half: commit it, and record the rest as open work in the same commit |
| Which data may only some people see? Does every look have to be recorded? | One shared way to read it, which checks and records. No slice gets another way to that data |

## What it costs

| You get | You pay |
| --- | --- |
| A feature change stays in one place | Another database or mapping tool reaches every slice |
| Each request is as simple as its own rules | Slices are built in different ways, and a reader has to follow each one |
| Work on different slices with few conflicts | The writers of a shared rule are spread out. Every new slice is a new chance to copy the rule, skip the log or write around the guard |
| A big change shows up as a list of requests | Somebody keeps the writer table (who changes which fact), the shared register (what is shared, why and by whom) and the checks true |

- **Nothing changes at run time.** All slices share one process and one database. A slow query in one slice can use up the connections that others need. When shared run-time code stops, it stops for everybody.
- **The shared rules have to come early.** When the shared rule isn't there yet, the second slice copies it from the first.
- **You buy the control back** with one guard for each shared rule, a database constraint behind it, two lists that stay true, and checks in the build. For data with a legal duty, such as logging every look, slices only work with one shared read and a build check on it.

## How it shapes the parts

The words:
- A **request** is one thing that a caller asks the system to do or to tell them. A **command** changes something, and its result says what was done. A **query** only reads, and its result says what was seen at that moment.
- A **slice** is everything that one request needs and no other request needs. Its **handler** is the code that carries the request out.
- A **channel** is a way to reach a request: a website, a counter, a link in a message, a nightly job. One request with four channels is one slice with four thin entry points.
- A **guard** is the one piece of shared code that checks a rule and writes, in one protected step.
- **Say which kind you mean.** One slice for each request is the strict meaning. One folder for each feature, with a few related requests that share helpers, is coarser. Business modules with layers inside are not slices. The three lead to different designs.

What may be shared:

| What | How to treat it |
| --- | --- |
| A rule that must always hold, whoever writes (an invariant) | One guard. Every writer calls it, inside its own transaction |
| A business rule that several slices apply (a policy) | One named rule with one owner, but only when it passes the sharing test |
| Reference data, such as item types and opening hours | Share it. The owner decides the values |
| Tables | In one database, slices share them anyway. A change to the schema is shared work, and the writer table says which slices to test again |
| Technical help: connections, sign-in, the access log, request keys, events, adapters to outside systems | Share it freely, as long as it makes no business decision |
| Request and result types | Don't. A shared form collects optional fields for everybody |
| Another slice's handler | Don't. See rule 4 |

The sharing test. Share a rule only when all four answers are yes:
1. Do both mean the same thing to the business?
2. Does one person decide both?
3. Must both change at the same moment?
4. Would a promise break if one changed and the other didn't?

- When the answers are mixed, share only the neutral part, such as the arithmetic. Keep each value and its meaning in its own slice.
- One owner for both is not enough. That coincidence is the hardest one to spot.
- A shared rule needs shared inputs too. Say which kind of value it takes, such as a time with its offset. Otherwise, the same rule gives two answers.

How slices meet while the system runs:

| They meet through | It is safe when |
| --- | --- |
| Shared data behind a shared guard | Every writer uses the guard, inside its own transaction |
| An event that is recorded now and handled later | It is saved in the same commit as the change, and the receiver copes with getting it twice. Its name and its fields are a contract, so they are in the shared register |
| The caller, who looks first and orders later | Each request stands on its own, and the first answer counts only as advice |
| A direct call from slice to slice | Don't. See rule 4 |

With other structures:
- **Layers inside a slice** are fine where its rules justify them. One fixed path through the same layers for every request clashes with slices.
- **Modules** can hold slices, and then meet only through their public operations. A guard belongs to one module. A slice in another module reaches it through that module's public operation, never by importing a slice.
- **Ports and adapters, onion and clean** fit around the slices that need them. Ports and presenters for every simple query bring back one shape for everything.
- **A shared domain model** fits when several slices need the same rules about one thing. It is then a shared thing with an owner.
- **Separate read and write models** are a further decision. Slices already keep the code for reading and for writing apart, on one database.
- **Services** are a different decision too. Slices that share a rule need one transaction. Two services would split that rule across a network.

## Rules
The bold words are the same in the coding version.

1. **One request, one slice. Split when the outcome differs, not when only the channel or the permission does.** The slice list holds requests, not things such as "Orders", and not screens.
2. **A slice holds everything that only it needs: entry points, screens, request and result types, checks, queries and tests.** So its contract can be written and checked on its own.
3. **Nothing is shared because it looks alike. Share only what passes the sharing test.** Write down what you left apart on purpose, or somebody merges it later.
4. **A slice never uses another slice. It doesn't import one, and it doesn't call one's handler.** When a request seems to be made of two others, it is a request of its own.
5. **Shared code never uses a slice.** Otherwise a change to one feature reaches all the others.
6. **Every shared thing has an owner and a reason, written in the shared register.** The owner of a rule is the person who decides what it means. You decide where it belongs and what may use it.
7. **A rule that spans slices is enforced in one place, and every writer goes through it. Jobs and scripts are writers too.** Where the database can express the rule, ask for a constraint behind the guard. It also stops the writers that the design forgot.
8. **Everything that a command changes commits together. Work that comes after the commit is recorded in the same commit.** Say which work that is, and who picks it up.
9. **A query changes nothing, and its answer is only advice. The command checks again when it writes. A query may still record who looked at protected data.** Never design "show what is free, then confirm" without that second check.
10. **A feature change stays in one slice, unless a shared rule changes. New stored data also needs a migration, and that is shared work.** When a change touches several slices, name the shared rule that it changes.

Each slice may decide for itself how it is built inside: a plain procedure, a small object, or layers of its own. The style doesn't fix folder names or the storage technology either, but all slices share one database. Whether the slices sit at the top or inside modules is decided once, for the whole system.

## Steps
1. **Collect.** Write down everything that people, jobs and other systems ask for, in their words. Don't start from screens, tables or packages.
2. **Name.** Give each request a verb and an object that say what the caller wants. Mark it as a command or a query. Check the names with the owner.
3. **Merge** requests with the same intent, across channels and people. "Customer reserves" and "staff reserve for a customer" are one request with two permissions.
4. **Split** requests that hide several intents. "Update order" is the usual disguise. A new address, a cancellation and a pickup have different rules and different effects.
5. **List the writers.** For every command, the facts that it changes. For every query, what it reads, and who may see that. This is the writer table.
6. **Find the shared rules.** Where two slices write the same fact, ask which rule protects it, and who decides that rule. For protected data, look at the readers too.
7. **Run the sharing test** on everything that looks alike. Record both kinds of answers: shared, and deliberately not shared.
8. **Write the contract** of each slice that matters.
9. **Ask for the most important slice as the first piece.** It gets built through a real entry point, the real database and the shared rule, before any of the others.

When the code is already there, have a developer find this out. The code counts, and not the folder names:
1. List the entry points: routes, jobs, message receivers and admin commands.
2. Follow three requests to where their logic lives: a simple query, an ordinary command, and a command with a shared rule. Note every folder on the way.
3. For every shared module, ask what it is for, and who would decide to change it.
4. Build the writer table for one important fact. Every writer outside the guard is a forgotten writer.
5. Count the folders that each of the last ten feature changes touched. Mostly one means that slices work. Many every time means layers, whatever the folders are called.

When a layered system has to become sliced:
- Move one request at a time. Start with one whose changes hurt.
- Let the moved slice keep calling the guarded write that exists. There is never a moment when two pieces of code decide the same thing.
- While old and new versions run side by side, both write through the same guard and the same constraints.

## What to write in the design

| Write | What is in it |
| --- | --- |
| The slice list | For each slice: its name, command or query, its channels, and what it does in one line |
| The writer table | For each fact: the slices, jobs and scripts that change it, and the rule that protects it. For protected data, also who reads it |
| The shared register | For each shared thing: who uses it, why it is shared, who decides its meaning, and who keeps it. For an event: its name, its fields, who writes it and who receives it |
| Not shared, on purpose | What looks alike, where each one stays, and why |
| A contract for each slice that matters | The request, and who may make it. Every outcome, with the reasons for a refusal. The effects. The shared things that it needs. What is not its job. What has to be checked |
| The choice | Which kind of slices, the changes that it rests on, and what would reverse it |

- The choice goes into the HLD. The slice list, the writer table and the shared register stand in `src_architecture_design.md`, under "What holds everywhere". Each contract stands in the entry of its part, or where its line "Details" says. The developer and the design engineer work from these.
- Write facts, rules and owners. Folders and classes belong in the context docs.
- The writer table and the shared register go stale first. With every new slice, ask which facts it writes and which shared rules it must call.
- Every few months, hold the changes that you expected against the ones that came.

Which changes need the design changed first:

| Change | Design first? |
| --- | --- |
| The inside of one slice, such as a function that becomes an object | No, as long as its contract stays the same |
| A new slice | Yes. The slice list changes, and often the writer table |
| A rule becomes shared | Yes. The shared register gets a line with an owner |
| A shared rule is split | Yes. Its line goes, and a "not shared" line comes |
| A slice's model becomes a shared one | Yes. It is a new shared thing |
| Two slices become one, or one becomes two | Yes. The slice list changes |
| A slice is retired | Yes. The records of past requests stay readable |

## What to look for in a plan
- **"First A, then B."** Two slices are being chained. Ask for one slice with one commit.
- **The facts that it writes.** Each one goes through its guard or its shared rule, and the slice is in the writer table. A new writer changes the design.
- **Several slices at once.** The plan names the shared rule that changes. If it can't, a rule was copied earlier.
- **Something new that is shared.** It passes the sharing test, and it has an owner and a reason.
- **A business rule in a step around every request.** Send it back. The step hits requests that the rule isn't about, and it often can't tell "has no date" from "is allowed". Shared steps stay technical: logging, sign-in, request keys.
- **A call to an outside system.** It doesn't happen while the transaction is open. The plan says what happens to the saved work when the call fails. When that misses an agreed goal, it is a question for the owner, not a detail.
- **An answer from a query.** The command checks it again when it writes.
- **The tests.** Every channel, every outcome, and the new writer added to the tests of each shared rule.
- **Extra machinery.** A dispatch tool, a pipeline, ports around a simple query, a separate read model: each one needs a reason in this slice.

When a developer shows that it doesn't fit:

| The proof | What to change |
| --- | --- |
| Two slices answer the same case differently, and the owner means one rule | Make the rule shared |
| A shared rule has to change for one of its callers only | Split it, and record why |
| Most changes cross many slices | Move the shared rules into a domain model and keep the slices, or use modules with layers inside |
| Slices keep going around the guard | Strengthen the constraints and the checks. If that doesn't help, go back to one data layer |
| The slice is only a function and a query | Nothing. That is all a slice has to be |

## Watch for

| Sign in the design | What it is | Do this |
| --- | --- | --- |
| The list says "Orders" and "Customers" | Layers with new names | List requests |
| "Customer reserves" and "staff reserve" are two slices | A slice for each person or screen | One slice, and a permission |
| "Update order", without an outcome | A generic update | One slice for each intent |
| "Release, then reserve" | Chained slices | One slice, one commit |
| Several writers of one fact, and no rule beside it | A rule that gets copied sooner or later | One guard, one owner |
| A shared rule that nobody can say in one sentence | Two rules, merged because they looked alike | Split them, and write down why |
| A shared thing without an owner | The start of a common folder | Name an owner, or give it back to its slice |
| "Applies to every request" | A business rule hidden in a pipeline | Let each slice that needs it call it by name |
| No jobs and no scripts on the list | Forgotten writers | Add them, and send them through the guard |
| "Each slice owns its data" | Slices treated as services | One database for one application. A part that really needs its own data and its own release is a deployment decision |

- The number of slices is no goal. The list is as long as the list of different requests. Two slices that always change together and share every rule are probably one request. A slice that keeps growing branches for different callers is probably two.
- A big business change is mostly new slices, plus a few lines about shared rules. Those few lines carry the risk. Put them where a reader sees them first.
- Expect an agent in a hurry to copy a rule, to write its own SQL, and to merge things that only look alike. The shared register with its "not shared" lines is the defense, if the ticket tells the developer to read it first.

## Example
A shop lets customers reserve an item online and pick it up at the counter.

| Slice | Kind | Channels |
| --- | --- | --- |
| Reserve item | command | website, counter |
| Swap item | command | website, counter |
| Release reservation | command | website, counter, link in the reminder, nightly expiry job |
| Hand over item | command | counter |
| Count stock | command | counter |
| Offer freed item | command | the event "unit freed" |
| Find free items | query | website, counter |
| List today's pickups | query | counter |

| Fact | Who changes it | The rule that protects it |
| --- | --- | --- |
| Free units of an item | Reserve, Swap, Release, Count stock | Never more units reserved than there are on the shelf |
| Status of a reservation | Reserve, Swap (keeps it open), Release, Hand over | Only an open reservation can be swapped, released or handed over |
| A customer's phone number | Reserve. Read by Offer freed item and List today's pickups | Every look is recorded |

| Shared thing | Used by | Why it is shared | Who decides its meaning |
| --- | --- | --- | --- |
| Stock guard | Reserve, Swap, Release, Count stock | One promise: what is reserved is there | The owner |
| Status rule | Swap, Release, Hand over | All of them have to agree on what "open" allows | The owner |
| Protected read of phone numbers | Offer freed item, List today's pickups | One duty: every look is recorded | The owner |
| Event "unit freed", with the item | Written by Swap and Release, received by Offer freed item | It is the only contract between them | The architect |

- **The architect keeps all four:** where they belong, and what may use them.
- **Swap is a slice of its own,** not "release, then reserve". Between two commits, somebody else can take the last unit of the new item. The customer would have neither, and the old one would already be offered to the next person.
- **Release is one slice with four channels.** As four slices, one of them would sooner or later forget the event "unit freed".
- **Not shared, on purpose:** a reservation is kept for 14 days, and a return is accepted for 14 days. The owner decides both, but they mean different things. When the owner cuts the first to 7 days, nobody loses the right to return.

The contract of Swap item:
- Request: a reservation and the new item. Customers for their own, staff for any
- Outcomes: swapped. Or refused, because the reservation isn't open any more, or because no unit of the new item is free
- Effects: the reservation holds the new item, one unit of the old item is free, and "unit freed" is recorded. All in one commit. After a refusal, nothing has changed
- Needs: the stock guard, the status rule, the event "unit freed" with the item
- Not its job: telling the next person in line
- Check: both channels, two customers who want the last unit, and a refusal that keeps the old item and records no event

## Done when
- Every request, job and incoming message has one slice, and every slice has one intent
- Every fact with more than one writer has a rule, somebody who decides it, and one place that enforces it
- The owner has confirmed what each shared rule means, and what stays apart on purpose
- A developer can build each important slice from its contract without asking
- The design says which changes it expects, and what would reverse the choice

## Then open
- `cache/code/which_one_fits_vertical_slices_or_layers.md` when the choice is still open
- `subjects/rules_that_must_never_break.md` when you design the guard for a shared rule
- `cache/deployment/modular_monolith.md` when the slices sit inside modules
- `cache/dependencies/hexagonal.md` when a slice has to run without its outside system
- `cache/storage/cqrs.md` when reading needs a model of its own
- `subjects/changing_what_exists.md` when an existing system moves to slices
