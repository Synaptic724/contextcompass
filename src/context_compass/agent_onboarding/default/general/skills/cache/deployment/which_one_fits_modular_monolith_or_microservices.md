# Which one fits: a modular monolith or microservices, for a small team

Purpose
- Decide how many separately released programs the system needs, so that it keeps its promises at the lowest cost to build and run.

Use it when
- A system needs a shape, and nobody has settled whether it ships as one application or as several.
- The shared release holds one part back, one part is overloaded, or one part keeps stopping the rest.
- A law, a contract or a security policy says that some data or some function must be kept apart.
- Someone asks for microservices, or the services that exist always ship together.
- The team grows, or a second team takes over a business area.

The options
- **Plain monolith.** One application, one database and one release. Nothing enforces boundaries between the business areas.
- **Modular monolith.** One application and one release, divided into modules by business capability. A business capability is something useful that the organization does, such as taking orders. Each module has a public interface, private code and private data, and the build checks the boundaries.
- **Modular monolith with one extracted service.** The core stays one application. One capability runs as its own service, because a measured need or a hard requirement demands it.
- **Microservices.** Several services. Each one covers a business capability, owns its data, is deployed alone and is called over the network.

Two smaller moves work inside one release. When the need is load or slow work, try them before any service:
- **A worker process** runs from the same code and ships in the same release, with its own computing resources. Slow or heavy work can't starve the rest.
- **A read-only copy** of the data takes heavy reads off the main database. It lags a little, and nobody changes data through it.

Ask first
- Start with the first three questions. Skip what the owner has already answered.
- Ask for a real release, a real load or a real failure, not for a preference.
- Look for the strongest constraint. Don't count rows. One binding need can justify one service, and that still doesn't justify splitting everything.
- Is only the browser application slow to release? Then this is the wrong question. Open `cache/deployment/micro_frontends.md`.

| Question | If the answer is... | It points to... |
| --- | --- | --- |
| 1. Which part needs its own release, its own resources or its own failure boundary? What happens today when it shares them? | Nothing bad. Everything can ship together | One application |
| | Manual steps make every release slow | One application, with an automated release |
| | Slow work in the background starves the rest | A worker process |
| | Heavy reads slow things down, and they may lag | A read-only copy |
| | The release still holds this part back after automation, and its callers can work with two versions | Extract this part |
| | Its load is of another kind, such as live video, or its spikes still win after the smaller moves | Extract this part |
| 2. Which changes must happen together or not at all? | Some rules span business areas and must hold at once | Keep these areas in one module or one service, with one transaction |
| | Each area can commit alone, and people accept a pending or slightly late result | Services are workable |
| 3. Who builds, runs and answers for each part, and how settled are the boundaries? | One team that talks every day, or boundaries that still move | One application: plain if it is tiny, modular if the areas have their own rules |
| | Several teams that each own a business area through on-call, boundaries that have been stable for years, and teams that wait for each other's releases | Services along those teams |
| 4. Who deploys, watches and answers alerts, and with which tools? | The developers, part time, with few tools | One application. Agents make code cheaper to write, not cheaper to run |
| | A platform or a team already does this for other systems | A service costs less here. The other answers decide |
| 5. What does "kept apart" require, exactly? | Limited access and separate credentials | Perhaps one application, with database roles and one way in, if whoever set the requirement accepts that |
| | Its own process, store, network or audit scope | Extract this part, on its own infrastructure |
| | It is card data, and the payment provider can hold it | No service for this reason. Keep only the provider's reference |
| 6. If one part fails, must the others go on? | A short outage of everything is acceptable | One application, perhaps in several copies |
| | One part has to survive | Timeouts and a worker process first. A service if they can't guarantee it |
| 7. Does a part need another language, runtime or specialist product? | Yes | That part as a service, or a bought product behind an adapter |
| 8. What is the budget for running it, and when is the first release due? | Small, and soon | The smallest option that keeps the rules and meets the hard requirements |

Where each one works best
- **Plain monolith:** a very small team, a small system that mostly stores and shows records, or a product so uncertain that speed matters more than structure. It can still protect its key rule, with one function and a database constraint. It stops fitting when several people change the same code for different business reasons, or when nobody can say which code owns a rule.
- **Modular monolith:** one team, business areas that can be told apart while their boundaries still move, and rules that must hold across them at once. It doesn't fit a part that needs its own release, its own runtime or real isolation. A module isn't a security boundary, and a crash in one module stops all of them.
- **One extracted service:** one capability with a measured need or a hard requirement that the others don't share. It doesn't fit when nobody measured the need, or when the capability and the core share a rule that must hold at once.
- **Microservices:** several conditions together. Teams each own a capability, the boundaries are stable, separate releases or scaling are really needed, and the tools and people to run distributed software are there. It rarely fits one team of two to eight developers. The strongest argument for services is that teams stop waiting for each other, and one team has nobody to wait for. Three developers with one service each are still one team, with three services to keep on call.
- **Larger teams:** the answer moves toward services when several teams each own a capability end to end, or when a platform team already runs services. Size alone doesn't decide. Many teams can share one modular monolith.

What each one costs

| | Plain monolith | Modular monolith | With one extracted service | Microservices |
| --- | --- | --- | --- | --- |
| **Running it** | One thing to deploy, watch and log | The same | The core, plus one full set: pipeline, monitoring, tracing and on-call cover | A full set for each service, and a platform under them |
| **Changing it** | Easy while it is small. Coupling grows unseen | Most changes stay in one module. Moving a boundary is a refactoring | The same in the core. Across the service boundary, a contract changes and data moves | Easy inside one service. Moving work between services moves code, data and contracts |
| **Testing it** | Everything in one process. Testing one area alone takes discipline | Each module through its interface, with stand-ins | The same, plus contract and version tests at one boundary | Each service alone, plus contracts, old and new versions together, and an environment with every service |
| **Data that has to agree** | One transaction | One transaction, if the modules really share it | One transaction in the core. Across the boundary: request keys, an outbox or a saga | One transaction inside a service. Between services: request keys, an outbox or a saga, and results that show up late |
| **Response time** | Local calls | The same | Network time on calls to the service | Each remote call adds network time, timeouts and retries, and a chain adds them up |
| **Load** | More copies of the whole, or a worker process | The same, and heavy work is easier to move into a worker | The service scales alone | Each service scales alone. This pays only when the loads differ sharply |
| **Failure** | One crash stops everything | The same. Workers and timeouts limit the damage | The service can fail alone, if the core can handle that | Contained only if the callers handle it. A request that needs two services, each up 99.9% of the time, works about 99.8% of the time |
| **Sensitive data** | One place to control. A shared login reaches everything | One way in through a module, with database roles behind it | Its own store and credentials | The same for each service, with more network, secrets and stores to protect |
| **First release** | Fastest | Close to the plain one | The same, if the service comes later | Slowest. The platform and the contracts come first |

A request key lets the receiver recognize a repeat. An outbox saves a message in the same transaction as the change that it reports. A saga splits the work into local steps, each with a step that settles it when a later one fails.

What combines, and what clashes
- **Combines: modules now, services later.** A module's public interface can become a contract, and its private data can become a database. This stays possible while nobody touches another module's tables, calls go through public interfaces, and modules form no cycles. Expect to redesign the interface then. Local calls can be small and frequent. Remote calls have to be fewer and coarser.
- **Combines: domain-driven design with either.** A bounded context is the area where one model and its words hold. It can be a module now and a service later, and it doesn't have to be a service.
- **Combines: layers, vertical slices or hexagonal architecture with either.** They arrange the inside of a module or a service. They don't decide what ships together.
- **Combines: events with either.** They connect modules inside one application, and services across a network.
- **Clashes: a shared transaction and a later split.** When two modules have to commit together, extracting one of them breaks the rule, unless the business accepts a pending state.
- **Clashes: shared tables and separate releases.** Services that share tables have to release schema changes together. They pay for independence and don't get it.
- **Clashes: preparing for services and staying simple.** Events between all modules, "in case one becomes a service", give up today's simple transaction for a future that may not come.

What would change the answer

Toward one service, or several:
- A second team owns a business area end to end, and the shared release holds it back.
- A measured release problem remains after automation, in a part whose callers can work with two versions.
- A part gets a very different load or runtime.
- One module keeps stopping the whole application, despite timeouts and worker processes.
- A law, a contract or a security policy demands separate infrastructure for a part.
- A platform with on-call cover already runs for other systems. This lowers the price of each service.

Back to one application:
- Services ship together, share a database or fail together. That is a distributed monolith: the cost of services without the independence.
- Most changes touch several services. The boundaries are in the wrong place.
- Running the services takes more of the team's time than building features.
- A rule must hold at once across two services, and the business won't accept a pending state.

From modules to a plain monolith:
- The system stays small, one person maintains it, and the checks cost more attention than they save.

Write the signs that apply into the decision, as what would reopen it.

Then open
- `cache/deployment/modular_monolith.md` for one application with modules, with or without a service beside it.
- `cache/deployment/microservices.md` for each service, and for moving a capability out of a running application.
- `subjects/work_in_the_background.md` (architect, developer) for a worker process.
- `cache/storage/which_one_fits_separate_reads_and_writes.md` when heavy reads are the problem.
- `cache/domain/domain_driven.md` to find the boundaries.
- `cache/dependencies/hexagonal.md` to keep the rules inside a part away from its database and its providers.
- `cache/contracts/api_design.md` for the contract of a service.
- `cache/data/schema_evolution.md` when stored data changes while old and new versions both run.
- A plain monolith needs no skill of its own. Keep the key rule in one function, with a database constraint behind it.
