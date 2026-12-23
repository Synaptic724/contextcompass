# contracts: what the other side may count on

For the architect. Open one of these, not all of them. While you work out a design, open each one that was chosen.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/contracts/which_one_fits_cross_cutting_concerns.md` (4,833 tokens)
  - Choose where a policy that touches many parts should run, so that it covers every route it promises to cover and counts nothing twice.
  - Open it when: One policy, such as timing, logging, tracing or an access check, has to change in several parts that have nothing else in common; or callers share a helper, but each one still decides where it starts, what ends it and what counts as a failure; or somebody proposes a decorator, middleware, an interceptor or an aspect; or two routes do the same work and report different counts.
- `agent_onboarding/default/general/skills/cache/contracts/which_one_fits_events_or_directed_requests.md` (5,585 tokens)
  - Choose, for each interaction, between asking a known part to act and announcing a fact that other parts react to.
  - Open it when: One change has to set off work somewhere else, and nobody has settled who decides what happens next; or every new reaction to a change means another edit to the part that makes the change; or a caller waits for slow follow-up work before it gets its answer; or someone proposes a broker, a queue or an event bus, but can't name the interaction that needs it; or follow-up work gets stuck, and nobody can say who owes the next step.
- `agent_onboarding/default/general/skills/cache/contracts/which_one_fits_interfaces_across_teams.md` (4,466 tokens)
  - Helps you find out what to settle first when one part, team or company has to rely on another.
  - Open it when: One part relies on another that has a different owner, release or company; or each side thinks that the other one answers for the result; or a part or a supplier has to be replaceable, and work can be running when that happens; or the `contracts` setting is `open` or `choose`. On `choose`, offer only the names on its list. On `locked`, open the locked method instead. On `none`, stay with the direct agreement.

## Then: how it's done

- `a_package_for_others.md` (6,363 tokens): A package for others: design version
  - Design a library or a framework that other people install, call and extend, so that you can still change it once they have it.
  - Open it when: "Other people will build on this." They install it, call it, replace a piece of it, or hook their own code into it; or you ask where it runs and what that costs each month, and the answer is "in their programs"; or somebody outside wants to write their own version of a part, and you will never see that code; or nobody can say what belongs in the main package, and what in an extra.
- `api_design.md` (9,090 tokens): API design: design version
  - Helps you decide what programs that you don't control may ask for, what they get back, and how that can change without breaking them.
  - Open it when: A program that isn't released together with the system will call it over a network: web pages, phone apps, partners, another service; or an existing API gets a new operation, field or value, or has to lose one; or you have to choose between HTTP resources, gRPC and GraphQL; or replies can get lost, lists can grow, or private data crosses the interface.
- `aspect_oriented.md` (9,089 tokens): Aspect-oriented design: design version
  - Give a policy that cuts across many parts a design of its own: what counts as one, which routes it covers, in which order it runs and what happens when it fails.
  - Open it when: A change to one policy, such as timing, logging, tracing or a check, means edits in several parts that have other jobs; or callers share a helper, and each one still decides where it starts, what ends it and what a failure is; or two routes do the same work and report different numbers; or a policy has to reach code that no wrapper and no host can reach.
- `component_based.md` (12,291 tokens): Component-based design: design version
  - Divide a system into components that state what they offer and what they need, so that each one can be assembled, checked and replaced without touching the rest.
  - Open it when: A part will change or fail on its own schedule, such as a bought service or a provider that needs a backup, and the rest has to keep working; or a rule has to hold in one place and be tested there, such as "every access is logged"; or somebody asks whether one part can replace another, and nobody can answer without reading code; or a part has to be replaced while it still holds unfinished work.
- `contract_first.md` (9,944 tokens): Contract-first design: design version
  - Helps you settle what a call promises before anyone builds it, so that no change surprises a caller.
  - Open it when: Something that relies on this interface can't change on the same day as the interface: an installed app, another team, an outside company, or an older version that stays in use; or a wrong guess about an answer would hurt someone: the last item promised twice, "done" for something that only started, private data in a message; or the system relies on somebody else's interface, and you need to know what you may count on; or an agreed interface has to change, and you need to find out who would notice.
- `event_driven.md` (11,269 tokens): Event-driven design: design version
  - Decide which facts the parts announce, who owns each fact, and who answers for work that takes several parts.
  - Open it when: Several parts react to the same fact, each for its own reasons, and more reactions are coming; or a slow or failing part, such as an outside provider, must not hold up the main work; or every new reaction means another edit to the part that makes the change; or a system publishes events, and nobody can say what happens after one of them.
- `service_oriented.md` (11,182 tokens): Service-oriented design: design version
  - Decide what the system offers, to whom and on what terms, and which part answers for each promise.
  - Open it when: Several consumers need the same capability, or a capability belongs to somebody else, such as an outside provider; or a rule must hold whichever screen, job or partner acts; or two places in the code decide the same thing; or sensitive data needs one way in, with one policy and one log; or another company's software will call this system; or the owner says "services" or "SOA"; or you work out the design of an existing system. If it has more than one consumer, or depends on somebody else, it has services already, whether or not anyone designed them.

## What only the developer has

`connect_to_another_system`.

The developer chooses among these. When a promise depends on one, name it in the design entry, with the promise it keeps. The developer then opens the skill for it.
