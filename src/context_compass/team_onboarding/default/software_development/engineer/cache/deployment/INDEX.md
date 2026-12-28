# deployment: what gets released, and what runs it

For the developer. Open one of these, not all of them. In a team, the architect chooses. Open this to understand a choice, or to push back on it.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/deployment/which_one_fits_modular_monolith_or_microservices.md` (5,801 tokens)
  - Decide how many separately released programs the system needs, so that it keeps its promises at the lowest cost to build and run.
  - Open it when: A system needs a shape, and nobody has settled whether it ships as one application or as several; or the shared release holds one part back, one part is overloaded, or one part keeps stopping the rest; or a law, a contract or a security policy says that some data or some function must be kept apart; or someone asks for microservices, or the services that exist always ship together; or the team grows, or a second team takes over a business area.
- `agent_onboarding/default/general/skills/cache/deployment/which_one_fits_one_system_or_one_for_each.md` (4,976 tokens)
  - Help the architect and the owner decide whether a second customer, branch or country joins the system that's there, or gets an installation of its own.
  - Open it when: Software that was built for one is going to serve more: a second branch, twenty customers, another country; or a big customer wants their own database, their own release day, or something that nobody else gets; or somebody asks for "multi-tenant" (many customers in one system), or wants a copy for each place "because their things are separate anyway"; or every customer has an installation already, and keeping them alike takes more and more time.
- `agent_onboarding/default/general/skills/cache/deployment/which_one_fits_what_runs_it.md` (5,503 tokens)
  - Settle what the software is built with and where it runs by what it has to keep, and tell the owner what that costs each month.
  - Open it when: Step 7 of the design conversation: "What do we build it with, where does it run, and what does that cost each month?"; or a developer proposes a platform, and the architect has to decide; or something needs a place to run, such as a nightly import or sending messages; or somebody says "serverless", "cluster" or "it scales", and nobody has named the goal that needs it; or the bill is higher than what the owner heard.

## Then: how it's done

- `micro_frontends.md` (10,522 tokens): Micro-frontends: coding version
  - Build a front-end part that is released and restored alone, works with older and newer versions around it, and leaves users a way on when it is missing.
  - Open it when: The design entry or the design ticket gives a part of the user interface its own release; or you change a shell, a route rule, a manifest, or the contract between a shell and a part; or you release, restore or retire a version of such a part; or users report an old screen, a loading sign that never ends, or an answer that belongs to an earlier visit.
- `microservices.md` (8,223 tokens): Microservices: coding version
  - Build a service that ships alone, works beside older versions, and stays right when replies get lost and messages repeat.
  - Open it when: The design entry or the design ticket says that the part is a service of its own, or that it calls one; or you change a contract, an event or stored data that another version still uses; or your code calls another service of the system over the network, and the reply can get lost; or you write code that handles events from another service.
- `modular_monolith.md` (8,552 tokens): Modular monolith: coding version
  - Build a change so that each module stays the only place that decides its rules and changes its data, and the other modules can rely on what it promises.
  - Open it when: The design entry or the design ticket says that the part is a module in a modular monolith; or your change needs data or work from another module; or you write a job, a script, an import, a report or a migration that touches business data; or two requests can want the same thing at the same moment; or a change in one module has to start work in another.
- `serverless.md` (11,352 tokens): Serverless: coding version
  - Write functions that can be stopped, repeated or run side by side at any moment without losing work, doing it twice or breaking a rule.
  - Open it when: The design entry or the design ticket says that the part runs on functions; or you write or change a handler, a trigger, a time limit, a retry setting or a failure store; or the runs are green, and work is late, missing or done twice; or you move work between a function and a resident worker.
