# deployment: what gets released, and what runs it

For the architect. Open one of these, not all of them. While you work out a design, open each one that was chosen.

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

- `micro_frontends.md` (10,157 tokens): Micro-frontends: design version
  - Decide whether the screens of one product need separate releases, and cut them so that each part holds one whole user task and has one lasting owner.
  - Open it when: A finished fix to one user task keeps waiting for an unrelated release, even though the pipeline is reliable; or two or more lasting teams each answer for a different user task in the same product; or a system is said to have them, and you have to find out whether that is true.
- `microservices.md` (8,935 tokens): Microservices: design version
  - Decide which parts deserve to ship and run on their own, and settle what each one owns, what it promises and who runs it.
  - Open it when: One part has a proven need for its own release, load, runtime or isolation, and a smaller move didn't meet it; or several teams each own a business area from building to on-call, and they wait for each other's releases; or a capability has to move out of an application that is in use; or services exist, and they ship together, share tables or fail together.
- `modular_monolith.md` (9,142 tokens): Modular monolith: design version
  - Cut one application into modules by business work, so that every rule and every fact belongs to one module while everything still ships as one release.
  - Open it when: One team ships one application, and its business areas have their own rules and change for their own reasons; or some rules span those areas and must hold at once, so one database transaction has to cover them; or the same rule lives in several places, such as a screen, a link in an email and a nightly job, and nobody can say which one is right; or the boundaries between the areas still move. Inside one application they are cheap to move; or one module asks for its own release, and you have to decide whether it leaves.
- `serverless.md` (11,555 tokens): Serverless: design version
  - Decide whether work should run on functions that a provider starts for each input, and design it so that nothing is lost when one of them stops.
  - Open it when: Work is short and comes in bursts, with idle time between them, and it can wait a little; or background work needs a place to run, and there is no suitable host yet; or the owner says serverless, functions, or "scale to zero"; or an existing system runs on functions, and you have to work out what it promises.
