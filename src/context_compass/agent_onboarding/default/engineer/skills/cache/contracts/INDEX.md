# contracts: what the other side may count on

For the developer. Open one of these, not all of them. In a team, the architect chooses. Open this to understand a choice, or to push back on it.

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

- `a_package_for_others.md` (3,091 tokens): A package for others: coding version
  - Change a package that other people install, without breaking their code by surprise.
  - Open it when: People outside this repository install the package, and you change, rename or remove something in it; or you have to say which number the next version gets; or you want to "just clean up" something that others can call or extend.
- `api_design.md` (9,226 tokens): API design: coding version
  - Helps you build network operations that stay right when replies get lost, lists grow, and old callers keep calling.
  - Open it when: You write or change a handler, a caller or a contract file for an HTTP, gRPC or GraphQL interface; or you rename, remove or add a field, a value or an operation that a program outside your release uses; or you call somebody else's API, and know how it behaves. When you don't, open `cache/contracts/connect_to_another_system.md` first.
- `aspect_oriented.md` (8,751 tokens): Aspect-oriented design: coding version
  - Build a policy that runs around other code so that it covers the right calls, once each, and never changes their result by accident.
  - Open it when: You are about to add timing, logging, tracing, a retry or a check as a decorator, as middleware, as a proxy or as an aspect; or you change the signature, the registration or the overloads of a function that such a policy covers; or a count is wrong: two records for one request, or none.
- `component_based.md` (10,767 tokens): Component-based design: coding version
  - Build a component that states what it needs, keeps every promise it makes, and can be swapped without a surprise.
  - Open it when: You replace a provider, or upgrade something behind the same interface; or you change an error, a refusal, a log line or what `stop()` has finished. Each of them can be a promise; or you write startup code, stop code or a gateway to an outside service.
- `connect_to_another_system.md` (4,778 tokens): Connect to another system: coding version
  - Find out how another company's system really behaves before your code rests on it, and notice when that changes.
  - Open it when: "Here's their documentation, a PDF from 2019. What's `status: 7`?"; or "They gave us a key. Do I just try it?"; or "They have no interface. We download their page every morning."; or "It's only there from Monday to Friday, eight to six."; or "They switch off the old interface on March 1. Here's the new documentation."; or a piece will call a system that nobody here has called yet.
- `contract_first.md` (9,382 tokens): Contract-first design: coding version
  - Helps you build either side of an interface so that it keeps its promises, and prove that before the release.
  - Open it when: You change something that a caller outside your ticket relies on; or you call something across a network, and have to handle a refusal, a repeat or silence; or you replace a provider, or move to a new version of one.
- `event_driven.md` (10,120 tokens): Event-driven design: coding version
  - Build publishers that never lose or invent a fact, and consumers that stay right when events come twice, late or in the wrong order.
  - Open it when: The design entry or the design ticket says that your part publishes events or reacts to them; or you are about to add a publish call, a consumer, or a field on an event; or something happens twice, or an old event undoes a newer one; or a message has to go out if, and only if, a change was saved; or you have to change an event that other parts already read.
- `service_oriented.md` (8,879 tokens): Service-oriented design: coding version
  - Build services that keep their promises, and consumers that rely on nothing but those promises.
  - Open it when: The design entry or the design ticket says that your part offers a service or uses one; or you are about to read or write another part's table, because it's faster; or a consumer needs several calls for one business goal; or a call got no answer, and you don't know whether it worked; or you add or change an operation, a field or an outcome that others rely on; or you connect a job, an import or an outside provider.
