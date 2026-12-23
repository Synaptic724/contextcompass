# Layered architecture: design version

Purpose
- Say what each layer decides, which layer may use which, and which skips are allowed, so that every rule has one home that all callers reach.

Use it when
- Several callers need the same rules, and the rules, the screens and the storage change for different reasons
- One storage format, one way of showing things or one business rule changes for many requests at once
- The design entry, the ticket or the `code` setting names layers
- An existing system has layers, and nobody can say which shortcuts are allowed

## Don't use it when
- One short function can check, save and answer, and hardly any rule is shared. That is enough. Pull a rule out once several operations have to agree on it.
- Most changes are about one whole feature, and the features have little to reuse from each other. Slices keep such a change in one place.
- The need is to swap or to fake an outside provider. An interface at that one boundary solves it.
- The need is a separate release, more capacity or isolation from failures. Layers run together.
- The layers would be built for features that don't exist yet. One working route comes first.
- If `code` is `locked` to layers and one of these is true, say so once, with the reason. The owner decides.

## Ask first

| Ask | What the answer decides |
| --- | --- |
| Who or what can start this? Every screen, link, reply, nightly job, import and script. | Where a rule has to live. When it sits in one screen, all the others go around it |
| What does the person want to get done, and which answers can they do something with? | The operations and their outcomes |
| Who may do this for whom, and how do we know who is asking? | The permission check in the application |
| What must happen together? If half of it fails, what should be left? | What one operation promises, and what commits together |
| Can two people want the same thing at the same moment? | Which rules have to be enforced at the write |
| Which results may anybody see? Which ones need a check, fewer fields, or a record of who looked? | Which skips can be allowed at all |
| What were the last changes, and what are the next ones? One feature each, or one rule for everybody? | Layers, slices or both |

## What it costs

| Layers can give you | They can cost you | What to do |
| --- | --- | --- |
| One place for common rules and for storage details | Every feature change crosses the same packages | Take one real feature change, and count the files and contracts that it touches |
| Rules that can be tested with plain values | Interfaces that exist only for tests | Keep an interface when a test can use it to try something that matters, such as a failed save |
| One operation that checks and logs for every channel | Every bypass, job and cache needs the same care | List who can reach the data, and with which database role. The layout protects nothing from a process with the same access |
| A simple release, with all layers in one process | A layer on its own host brings lost replies, versions and retries | Ask which measured need a separate host would serve |
| Clear homes for reviewing a shared change | Handoffs, when people are split by layer | Let one developer take a change through all the layers |

- The number of layers says little about speed. Repeated lookups, paging at the wrong point and copies of a result cost time. Measure those.

## How it shapes the parts

What each layer decides:

| Layer | It decides | It leaves to others |
| --- | --- | --- |
| **Presentation** | How one channel asks and answers: can the input be read, and which words does the answer use? A channel is a browser, a staff screen or an import command | What the caller may do, and what the business allows |
| **Application** | What one use case does: who may do it, which facts it needs, what commits together, which outcomes there are | What a business word means, and how facts are stored |
| **Domain** | What the business words and rules mean: how long, how heavy, what counts as a clash | Where the facts come from |
| **Data access** | How facts are stored and read, and how a rule holds at the write | What the rule means |

- In a small program, application and domain can be one business layer. The four jobs stay recognizable.
- Adapters to outside systems, such as messages and payments, sit beside data access, with operations of their own. Saving something never sends something in silence.
- **A rule can be defined in one place and enforced in another.** The domain says what a clash is. The store makes sure that two clashing writes can't both commit. Write both places down.

Where each check goes:

| The check | Its place |
| --- | --- |
| Can this date, number or file be read? | Presentation |
| Who is asking? | The entry point, from the sign-in |
| May this person do this, for that person? | Application |
| Does the business allow it? | Domain, called by the application |
| Is it still true at the moment of writing? | Data access, at the write |

The answers that an operation can give:

| What happened | Who says so | What the caller can do |
| --- | --- | --- |
| The input can't be read | Presentation | Correct it |
| The business doesn't allow it | Domain, called by the application | Choose something else |
| Somebody else was faster | Data access, at the write | Choose something else |
| It failed, and certainly before the commit | Data access | Try again |
| The reply got lost, and the work may be saved | Application | Ask about the first request. Don't start a new one |
| The same request came again, but with other input | Application | Look up the first one before starting another |

Which layer may use which:
- **Strict (closed):** a layer uses only the next one down. **Relaxed (open):** it may also use one further down.
- The table of allowed uses says which whole layers may use each other. A **skip** is an exception to that table, for one caller and one operation.
- With four strict layers, the application can't use data access. The domain then has to pass the storage operations on. If you want a domain without storage, let the application use both, and write that into the table. The design is then relaxed.
- Say whether the table covers imports, calls or both. A storage type in the signature of a screen breaks an import rule, even when the call goes through the application.
- **Who owns the storage interface?** In the classic form, data access offers it and the application uses it. With dependency inversion, the application says what it needs, and data access fulfills it. The call still runs down to the storage. Only the dependency turns around. Choose this when storage or a provider has to vary, or has to be faked in tests. It contradicts a strictly downward rule, so change that rule with it.

What crosses between layers:
- Translate where the form or the trust changes: at the channel, at the storage, and where some fields must not go out.
- One stable value may cross several layers when all of them mean the same thing by it. Copying every field through four classes hides nothing.

A layer is not a tier:
- A **tier** is a part that is hosted separately. Several layers can run in one process, and two processes can share a tier.
- A call to another host can fail in a new way: the work is saved, and the reply gets lost. Don't move a layer out for tidiness.

With other structures:
- **Modules:** when the layers of a big application get crowded, split by business area first, and put layers inside each area. An area can also use slices inside.
- **Slices** can sit beside layers, when the changes differ from area to area. Both use the same guards.
- **Ports and adapters, onion and clean** make the dependencies point inward. A domain that imports a database driver contradicts all three.
- **Services** can have layers inside. They don't ask for one service for each layer. When parts compete for resources, try a focused query or a worker process first.

Three drawings with three meanings:
- Imports, steps at run time, and hosts are different drawings. Say in each one what its arrows mean.
- A drawing of the imports can't show whether a route really calls the rule.

## Rules
The bold words are the same in the coding version.

1. **Each layer decides one kind of thing. Presentation handles the channel, application runs the use case, domain defines the business rules, data access hides the storage.** Draw the line where the reasons to change differ.
2. **A business rule lives where every caller reaches it. Jobs, imports, links and replies are callers too.** Go through the list of ways in for each rule.
3. **Permission is decided in the application, from a verified identity. Never from a field that the caller sends, and never only in a screen.** The operation also limits the fields that go out. A browser that hides a phone number has already received it.
4. **A layer uses only what the design lets it use. Every allowed skip is named: one caller, one operation, one result.** A door to a whole package lets everything through.
5. **A skip never passes by a permission check, a log or a guard. It ends when its result starts to promise more.** Public names are fine. "Still free today" is a promise. A guard is the check that is made in one step with the write. See rule 6.
6. **A rule that two requests can break at the same moment is enforced at the write. The domain says what the rule means, and the store makes it hold.** Name each thing that can be taken, such as the van and the driver. Each one needs its own protection. A list of free windows is only an invitation to try.
7. **What belongs together commits together, under one application operation. Not one commit for each data method.** Say what is left after a failure: a failed move keeps the old booking.
8. **Storage formats stay inside data access. No rows, column names or open queries travel up.** Then a new format changes one mapper, and no caller notices.
9. **Every outcome keeps its meaning on the way up. Unreadable input, a refusal, a failure and "we don't know" are four different answers.** Write next to each outcome what the caller can do.
10. **A layer that only forwards has to earn its place. It stays when it checks, translates, commits or keeps callers independent of the storage.** One line of code can be enough to earn it.

Functions or classes, three or four layers, one host or several: these may vary. Decide them for this system, and write them down.

## Steps
1. **Start with what somebody must be able to do.** Write one operation for each goal, with its request, its outcomes and its guarantee. The caller sees one operation, even when several tables change.
2. **List every way in:** screens, links, replies, jobs, imports and scripts. Several ways with one goal use one operation.
3. **Write each outcome** in words that the caller can act on.
4. **Place every check and every rule** with the table above. For each rule, say where it is defined and where it is enforced.
5. **Say what commits together,** and what follows after the commit. When an outside system is down, the saved work still counts, and somebody can see what is still open.
6. **Choose the layers:** three or four, strict or relaxed, and who owns the storage interface.
7. **Write the table of who may use what.** Question every skip. What does it return, who may see that, and which check does it pass by?
8. **Ask for one thin route as the first piece,** from the real entry point through the operation to the real store. Then the second channel. Then the rest, with the writes that compete.

When the code is already there, find the real path before you judge it:
1. Take one promise, such as "a canceled pickup frees the van and tells the driver".
2. Find every way in, also jobs, imports and scripts outside the code tree.
3. Follow each one to the saved rows, and to what the caller gets.
4. Write down which layer uses which today. Then settle with the owner which promises were meant, and decide which uses may stay.

When a layer rule changes in a running system:
1. Add the new way beside the old one. Old callers who don't send the new field keep the old meaning.
2. Test both ways, also with an old request that is sent again.
3. Move the callers and the jobs. Look for old copies: caches, exports and old versions that still run.
4. Take the old way out when nobody uses it.
5. Say how to go back: only to a tested way that keeps the guard. Facts that were saved in the meantime stay. A rollback without an error doesn't prove that people got the right answer.

## What to write in the design
- **What each layer decides** in this system
- **The table of allowed uses,** and whether it covers imports, calls or both
- **Each skip:** its one caller, its one operation, the exact fields, why it is safe, and what ends it
- **Each operation:** the request, who may make it, every outcome, what is guaranteed, and what is left after a failure
- **Each shared rule:** what it means, where it is enforced, and which ways in must reach it
- **How to see that it holds.** For example: two entry points ask for the same van at once. One wins, the other is refused, and one pickup with one notice is saved
- **The choice:** why layers, for which parts, and what would reverse it, such as workflows that grow apart or business areas that need boundaries of their own
- **Where it goes:** the choice goes into the HLD. Everything else goes into the design docs, or the design entry says where it is written out. The developer and the design engineer work from the design docs, and don't have to read the HLD or an SDD.

Which changes need the design changed first:

| Change | Design first? |
| --- | --- |
| A faster query behind the same operation | No, as long as the contract stays the same |
| A new skip, another caller for a skip, or more fields from it | Yes |
| A layer that is added, removed or merged | Yes |
| An operation that promises something else | Yes |
| Code that goes around the design | No. Fix the code. Don't redraw the table to fit it |

## What to look for in a plan
- **A new rule.** Every way in reaches it. If it sits in a screen, an import or a mapper, send it back.
- **A new way in.** It calls the same operation as the others, and it takes the identity from the sign-in.
- **A direct read.** The plan names the skip that allows it. If the read passes by a check, a log or a choice of fields, the answer is no, however fast it is.
- **A skip that returns more.** Another field, or a promise such as "still free today", ends the reason for the skip.
- **Several saves.** They share one commit. The plan says what is left when the second one fails.
- **Two at once.** The check and the write are one guarded step. "The domain checks it" is not an answer.
- **The outcomes.** A failure doesn't come back as an empty list. "Not saved" is only said when that is certain.
- **Old copies.** Caches, exports, old clients and running jobs follow the new rule too.
- **New wrappers.** Each new step says what it protects.
- **Quiet loosening.** The plan doesn't widen a skip, or teach a stand-in to accept more, to get a test to pass.

When a developer shows that it doesn't fit:

| The proof | What to do |
| --- | --- |
| "This step only forwards" | Look at what goes in and out, the side effects, the failures and the promises. If nothing gets lost, allow a named skip or drop the step. If it keeps the storage format away from the callers, it stays |
| A way in can't reach the rule | Move the rule to the application or the domain |
| Two requests both won in a forced race | Say in the design how the write is guarded |
| Ten feature changes in a row crossed every layer, and nothing shared changed | Try one of those features as a slice, with the same guard |
| Tests need a provider that fails on command | Let the application own an interface for that provider |
| The code does it differently | That alone changes nothing. Ask whether the promise is still wanted. If it is, the code gets fixed |

## Watch for

| Sign in the design | What is wrong | Do this |
| --- | --- | --- |
| "Strict layers", but the application uses data access | The design says one thing and allows another | Call it relaxed, and write that use into the table |
| "Validation is in presentation" | Format and business rules are mixed up, and a job gets around both | Leave only the format there |
| A skip that is safe because it is "read-only" | A read can pass by a permission check and a log | Ask what it returns, and who may see that |
| Most requests pass through layers that add nothing | Layers as a ritual, known as the architecture sinkhole. As a rule of thumb, about one request in five may simply forward | Follow some real requests before you open a layer. The number is a reason to look, not a limit |
| A clean drawing of imports, offered as proof | The route can be wired wrong, or the rule can trust a wrong input | Ask for a test through the real entry point |
| Every layer as a service of its own | New ways to fail, without a new business boundary | Keep them in one process |
| A services package full of unrelated methods | The features have grown apart | Put those workflows into slices, and keep the guard |
| A fast copy for one screen | It may be old, too wide, or not the only thing that the screen reads | Allow it only when it carries the rule and just the allowed fields, is fresh enough, and is all that the screen uses |

## Example
A parcel service takes pickups on its website, at the counter and from a nightly file of its big customers.

| Layer | What it decides here |
| --- | --- |
| Presentation | Web form, counter screen and file reader. They read dates and weights, and put the outcomes into words |
| Application | Book a pickup, cancel a pickup, list today's stops. Who may book for whom. The pickup and the notice for the driver commit together |
| Domain | A parcel weighs at most 30 kg. Two pickups clash when they need the same van in windows that overlap |
| Data access | Stores weights and times, and refuses the second of two pickups that clash |

- **Allowed uses:** presentation uses application. Application uses domain and data access. Domain uses nothing. Data access uses nothing above it. So this design is relaxed.
- **One skip:** the public list of drop-off points may read straight from data access. It returns names and addresses of shops, and nothing else.
- **Book a pickup,** as an operation. Request: customer, van, window and weight. Customers book for themselves, staff for anybody. Answers: booked, not allowed, too heavy, van taken, not saved, unknown. Guarantee: one pickup and one notice for the driver, or nothing. Ways in: web form, counter, nightly file.
- **What this prevents:** with the 30 kg limit in the web form, the nightly file would bring in 45 kg.
- **What stays closed:** a quick export of today's stops, straight from data access. It would pass by the permission check and the log, and it would hand out phone numbers.
- **How the skip ends:** the owner wants the list to show which points still have room today. That is a promise, not a name. The list now goes through the application, and the skip is taken out of the design.

## Done when
- Every rule has a home that every way in reaches, and a place where it is enforced
- Two readers of the table give the same answer about any call or import
- Every skip has one caller, one operation, its exact fields and an end
- Every operation has its outcomes, what commits together, and what is left after a failure
- The design says what would reverse the choice

## Then open
- `cache/code/which_one_fits_vertical_slices_or_layers.md` when the choice is still open
- `cache/dependencies/which_one_fits_dependencies_inside_an_application.md` when storage or a provider has to vary, or the domain has to stand alone
- `cache/deployment/which_one_fits_modular_monolith_or_microservices.md` when somebody wants to run a part separately
- `subjects/rules_that_must_never_break.md` when two requests can break a rule together
- `subjects/what_happens_when_it_fails.md` when a reply can get lost, or an outside system is involved
- `subjects/security.md` when protected data goes out
