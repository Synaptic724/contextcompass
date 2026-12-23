# Which one fits: When should you model a system as autonomous agents?

Purpose
- Decide whether some parties need a model of their own choices, or whether services with a durable workflow do the same job with less.

Use it when
- Somebody can refuse, start work or propose another way, and that changes what the system can do next.
- Someone asks for "agents", for a multi-agent system, or for parts that negotiate.
- One shared workflow keeps changing because an outside party changed its own rules.
- A language model will choose between actions, and outside parties with goals of their own are involved too.

The options
- **Services with a durable workflow** (the plain way). One worker holds each case, which is one piece of work from start to end. It saves the state, the timers and the outcomes, so it can go on after a restart. It reaches everything else through service interfaces.
- **Agent-oriented design.** Some participants have their own goals, facts, rights and choices. The design gives each one a role. It also sets the protocols: what each message means, and in which order messages may come.

Judge the plain way at its strongest. It can ask several providers at the same time, handle a refusal or a counteroffer, pick by one rule, keep deadlines and wait for a person's consent. In both options, a step without a decision stays a function or a plain call.

Ask first

Take the word "agent" apart. These are five decisions, and only the first one is the question here.

| Decision | What it asks |
| --- | --- |
| Agency | Who picks the means, and keeps going after a goal? |
| Services | Who answers for an ability, and what does its interface promise? |
| Approval | Who is entitled to make this one decision? |
| Language model | How does a proposal or an action get made? |
| Deployment | Where does the code run? |

A language model can work inside a plain workflow. Several agents can run in one application. An agent can sit behind an ordinary service interface. How much of the work a language model should steer is a question of its own: `cache/language_models/which_one_fits_call_workflow_or_agent.md`.

Then ask these. The first three choose between the two. The last three show what either one must have.

| Ask | If the answer is | It points to |
| --- | --- | --- |
| When did somebody last change the plan? What did they know, and what were they allowed to decide? | One party sets the whole policy, and each service reports the outcomes that it owes | The workflow |
| | Several parties refuse, start work or propose other means, from facts that they keep to themselves | Agent-oriented design. Check first whether the contracts with them already cover it |
| How often do the parties, or what they can offer, change while a case is open? | Rarely. The routes are known, and one rule picks | The workflow, with a dispatcher that asks all of them at once |
| | Often, and independently of each other | Agent-oriented design, with rules for joining, leaving and handing over open work |
| What did the best workflow miss, with the same facts, rights and time? | Nothing that anybody can name | The workflow |
| | Real chances. Or one party's change keeps forcing a risky release of everything | Agent-oriented design, in that part only |
| Which decisions belong to a person? | Any at all | Either one. Both need the same consent step, on exact terms |
| What may each party see? | An action, a time and a commitment. Its queue and its customers stay private | Either one. If a design needs more than that, change the means. Don't widen the access |
| If a reply is lost, who can say what really happened? | The part that made the change can, for the original request | Either one can recover |
| | Nobody, for now | Neither solves that. Both need an "unresolved" status and somebody who holds the case |

Where each one works best

| What you see | What fits |
| --- | --- |
| A small team can write the legal next steps, and the proof that each one needs, as a short table. One party sets the policy | The workflow |
| The next step is a lookup, a calculation or a fixed action | A plain call. The workflow around it still carries the case |
| A few known providers each know their own capacity. They can answer at the same time, and one rule picks | The workflow, with a dispatcher and a state for a refusal |
| Independent parties regularly bring new workable plans, change them, or decide whether to commit, from facts that they keep private. The shared workflow gets rewritten each time | Agent-oriented design for those parties. One coordinator can still hold the case |
| Several parties have to decide separately, or a decision still has effects after its holder is gone | Write down each right and its limits. A few such routes fit in service contracts and a workflow. Many that depend on each other earn the agent model |
| A permission, a way to ask for the status, or time is missing | Neither. Narrow the promise, or get what is missing. No method makes an unreachable decision available |

- **The workflow is a bad idea** when it has to copy the planning rules of parties that change on their own, or when it trusts its copy of facts that only they have. Its table then hides who still has to follow up, and which offers are still open.
- **Agent-oriented design is a bad idea** when a participant only passes messages on, when all roles share the same facts and rules, or when the talking uses up the time that the work needs.
- **In between:** a few real choices sit with others, and a short table still covers them. Write the dependencies, the roles and the protocols on paper. Build them as a workflow of services. This is the stronger start for a small team with known providers.

One job can go either way. A shop sends parcels with two couriers under contract. It asks both at once and takes the first one that can make the evening. That is a workflow. Later it works with thirty self-employed couriers. They join and leave during the evening, refuse, and propose other times from routes that they keep private. Now the couriers are worth modeling as agents. The coordinator and the desk that hands parcels out stay plain services in both.

When agent-oriented design fits, pick the method by the question that is open:

| Method | The open question |
| --- | --- |
| Tropos | What does one party rely on another for, and whose goal should the system take on? |
| Gaia | Who may do what, what must hold across all roles, and what progress does the whole owe? The early form assumes stable roles that work together. The extended form adds the environment, the rules for the whole organization, and who controls it |
| Prometheus | How does each scenario end up in messages, events and local plans, such as a plan for the late reply? |

No method brings these two mechanisms with it. Decide on each one separately:
- **BDI** (beliefs, desires, intentions) is for one participant that has to weigh its goals and decide when to change its plan.
- **Contract Net** is for finding, among several who qualify, the one who takes a task.

What each one costs

| | Services with a durable workflow | Agent-oriented design |
| --- | --- | --- |
| To change | One short table, easy while one party sets the policy. Hard once it copies each party's own rules | A party's plan can change behind a stable protocol. Roles, plans and protocols have to stay in step |
| To test | Replay the known states, with late replies and restarts | Test each participant on partial facts. Then replay late and conflicting messages across all of them. More orders of events are possible |
| Speed | No needless talk, and it can ask in parallel. One busy worker can hold up an urgent case | Finds a way without one central planner. Asking, choosing, accepting and replanning take time too |
| Growth | Cases run side by side. The guarded write still decides one at a time | Parties manage their own load. Finding and coordinating them costs more as the list grows. The guarded write still decides one at a time |
| Security | Fewer parties, so access is easier to check | Private facts stay with the party that has them. Each new participant, message and trace needs its own access rule |
| Team load | Fits a small team. Special branches get expensive when the providers differ | Protocol design, somebody who answers for each policy, recovery, and follow-up |
| First release | Usually sooner | Finds missing choices early. Negotiation and handover take longer to build and to try out |

What combines, and what clashes
- **The usual mix.** A workflow holds the case. Independent parties keep their own plans. Plain services guard the important write and the private data.
- **The same choice twice.** A state in a workflow and a plan in an agent can make the same choice. With the same facts, time and rights, users see no difference. What differs is who makes the decision, and who can change it.
- **Two categories of the config.** Agent-oriented design is under `domain`. Service-oriented and component-based design are under `contracts`. A project can use one from each.
- **A new participant.** A matching interface isn't enough. Somebody also has to settle the work that the old one left open.
- **Other methods fit beside either one.** Domain-driven design keeps the words and the shared rules clear. Contract-first design settles the messages. Event-driven design announces a change after it is committed.
- **Clash:** a promised answer by a deadline, and a party that may refuse or be late. Set a cutoff for asking, and a truthful fallback.
- **Clash:** one protected decision, and parties that each act after silence. Don't let a party act on its own timeout where doing it twice does harm.
- **No argument for either side.** Both need the consent step, the guarded write, a saved request key, a way to ask about the original request, and somebody who holds an open case.

What would change the answer
- **To agents.** Replay the chances that were missed. Independent parties had a workable way, and the workflow had no place for it, although it had the same facts and time. Name the choice that the participant would make, and name who commits the result.
- **Back to the workflow.** Asking everybody at once, with the same answers, gets the same chances with less coordination.
- **From bidding to a direct request.** A standing agreement gives one reliable route, and the handled exceptions cover the rest. Check that urgent work still finishes when that party declines or doesn't answer.
- **To fewer roles.** Traces show that roles repeat each other's facts and rules, or pass on a decision that none of them can change. Keep roles apart when their rights or duties differ, even in one process.
- **Open either one again.** Old work can't be recovered any more, because a provider changed, keys expired, or nobody can ask for the status.

Be fair when you try both. Give them the same routes, facts, times, rights and deadlines. A faster result says little when only one side saw the current facts. Count the effort for the stronger workflow too. Then compare, under the same load: usable results before the cutoff, wrong definite statuses, things done twice, unresolved cases, and the effort to recover.

Then open
- `cache/contracts/service_oriented.md`: the plain way. What each service promises, and what happens when a reply is lost.
- `cache/contracts/component_based.md`: the plain way. Replacing a provider while its work is still open.
- `cache/describing/state_machines.md` (architect, developer): the table of states and legal next steps.
- `cache/domain/agent_oriented.md`: agent-oriented design, also when you only want it on paper.
- `cache/language_models/what_it_remembers.md` (architect, developer): a language model makes one of the choices, and the case goes on for days.
