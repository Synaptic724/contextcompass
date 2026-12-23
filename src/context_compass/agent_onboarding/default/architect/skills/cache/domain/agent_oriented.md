# Agent-oriented design: design version

Purpose
- Decide where a participant with its own choice belongs in the design, and settle its goal, its rights, its messages and its open work.

Use it when
- A party can refuse, start work or propose another way, from facts that it keeps to itself, and that changes what can happen next.
- The parties, or what they can offer, change while a case is open. A case is one piece of work from start to end.
- One shared workflow gets rewritten each time a party changes its own rules.
- Open work can outlive the one who holds it, and nobody knows who follows it up.
- The owner names Tropos, Gaia, Prometheus, BDI or Contract Net, or asks for "agents".
- A language model will choose between actions inside the system.

## Don't use it when

- The step is a lookup, a calculation or a fixed action. Use a function or a plain call.
- One party sets the policy, and the legal next steps fit in a short table. Use a durable workflow: one worker that saves the state, the timers and the outcomes of each case.
- The providers are known, and one rule picks between them. A workflow can ask them all at the same time.
- The only reason is the word "agent" or a language model. A model can propose actions inside a plain workflow. Open `cache/language_models/which_one_fits_call_workflow_or_agent.md`.
- A permission, a way to ask for the status, or time is missing. No method makes that appear. Narrow the promise, or get what is missing.

**The middle way.** A few real choices sit with others, but a short table still covers them. Then use the method on paper: write the dependencies, the roles and the protocols (what each message means, and in which order messages may come). Build them as a workflow of services. This is the stronger start for a small team with known providers.

If the config locks this method and no party has a real choice, say so once. Bring the list from step 1 as the reason, and let the owner decide.

## Ask first

Ask about the last real case. Don't ask whether the owner wants agents.

| Ask the owner | What the answer decides |
| --- | --- |
| "When did somebody last change the plan? What did they know that the system didn't, and were they allowed to decide it?" | Own facts and a right to decide make a participant. Without such a case, a workflow is enough |
| "How often do the parties, or what they can offer, change while something is still open?" | Rarely: a fixed list and direct requests. Often: rules for joining, leaving and handing over |
| "Which decisions have to stay with a person?" | Each one becomes a consent step on exact terms. Silence is never consent, and neither is a notice that was sent |
| "What may each party see, and what does it keep to itself?" | What goes into a question, a proposal and an award. An award gives the task to one party |
| "When an answer doesn't come, who can say what really happened? Who looks after it until then?" | The authority for the fact, and the holder of the open case. If nobody can say, don't promise a yes or a no by a deadline |
| "What is worse here: that it happens twice, or that it doesn't happen?" | Whether a second try may start before the first one is settled |
| "What does fair, convenient or good enough mean here, and who judges it?" | A softgoal: a goal without a clear test. Agree on a concrete rule, and keep the softgoal beside it for a later look |
| "How late is too late?" | The cutoff, which is the first moment that is too late. All other times are counted back from it |
| "Who lets a new party in? What happens to its open work when it leaves?" | Who admits, and who settles |

When the owner names Gaia, ask which form they mean. The early form and the extended form ask for different things.

## What it costs

- Each participant adds messages, an access rule, a policy that somebody answers for, and a way to recover.
- Talking takes time. Asking, choosing, accepting and replanning can use up the window that they were meant to save.
- More orders of events become possible. So there is more to test, and more to trace after a failure.
- Dependencies, roles, protocols and local plans show one thing from several sides. Each change has to go through all of them.
- The protected write doesn't get faster. It still makes one decision at a time.

It pays back when independent parties keep changing their own plans, and that does real harm to the best workflow. Either it still misses results that matter, with the same facts, rights and time. Or each change forces a risky release of everything.

## How it shapes the parts

**Cut by choice and by right.**
- Give a part to each participant that has a goal and picks its own means.
- Put roles together when they use the same case, the same data and the same duties. Compare their permissions first.
- Keep roles apart when a right, a duty or a reason to change differs. They can still share a process.
- When a grouping makes one part write another part's data, turn that write into a request.

**Keep the protected parts plain.** The write that must never go wrong and the access to private details stay ordinary services with a contract. Participants ask them. Keep the one live award where the authority can check it inside its write.

**When parties come and go,** write who lets one in, and what it may do from then on. A party that leaves may settle its open work. It gets nothing new.

**Decide who can talk to whom. Then decide who chooses.** These are two decisions. A line between two parties gives neither of them a right.

| Arrangement | Who chooses | Take it when | What it costs |
| --- | --- | --- | --- |
| Hub, fixed order | A table with the order and the fallbacks | The table covers the real choices | Each new exception changes the table |
| Hub, local choice | The hub awards. Each party may decline or propose | The parties have their own facts and rules | A stuck hub strands its cases. Plan how its data and its cases are taken over |
| Parties pass work to each other | Still one holder of the case, who assigns it again | A party knows best who else can do it | The holder has to confirm that the first award is over |

**Take the method whose question is open.**

| The open question | Take | What it adds to the design |
| --- | --- | --- |
| Who relies on whom, and whose goal does the system take on? | Tropos | Dependencies, with what goes wrong when one fails. A goal tree with AND and OR. The capabilities needed at both ends |
| What may each role do, and what must hold for all of them together? | Gaia | Role schemas, protocols, rules for the whole organization, who can talk to whom, and who chooses |
| Which event starts which action, and who handles the late reply? | Prometheus | Scenarios with their failures, agent types grouped by shared data, an overview of all messages, and a local plan for each event |
| When does a participant persist, and when does it change its mind? | BDI: beliefs, desires, intentions | What it believes and why, its goal, its current plan, and the events that reopen the plan |
| Which of several parties gets this task? | Contract Net | A question to those who qualify, proposals, one award and a report, with a time limit for each |

- Tropos, Gaia and Prometheus are methods. BDI and Contract Net are mechanisms. Choosing a method doesn't choose a mechanism, and neither one says where the code runs. All of it can live in one application.
- **Gaia** has two forms. Take the early one when the roles are stable and work together. Take the extended one when parties come and go, or when a rule has to hold across several roles and routes.
- **BDI** earns its place when several lasting goals compete, and the usable plans change with local facts. For one goal and a few events, a short state table does the same.
- **Contract Net** earns its place when the parties know things that the asker doesn't, and nobody can say beforehand who will do it. When a known party is good enough, ask that party directly. It accepts or refuses, and there are no bids. This is called a directed contract.

**When a language model plays a role** (who decides, who checks and what happens without it is in `cache/language_models/a_language_model_inside.md`):
- A role doesn't need one. Fixed rules that pick between real actions from local facts are enough.
- The model proposes. Code around it enforces who may be asked, the single award, the time, and what may be shown.
- Give it only the facts for its role, with references in place of names and addresses.
- Its text settles nothing. A good explanation doesn't show that something happened.
- When it reads what strangers write, it may obey them. Open `cache/language_models/text_from_outside.md`.
- Several instances that read the same record are one witness. They can't find out what a lost reply said.
- Write its belief as a claim with its origin, its scope, when it took effect and when it was seen. Write its intention as the chosen plan, the holder, and what reopens the plan.
- Hold it against fixed rules and against a direct request, with the same guards, facts and time. Count the usable results before the cutoff, the wrong proposals that the guards caught, and the statuses that claimed too much.

## Rules

The developer has the same rules in the same words, each with its reason.

| Rule | What the design has to say |
| --- | --- |
| **An agent needs a real choice.** It has a goal, more than one way to act when things change, and the right to pick one. A timer, a mailbox or a forwarder doesn't make an agent. | The choice, and the ways to act |
| **Each case has one holder.** Only the holder moves the case on. A handover counts when the successor accepts it. Until then the old holder keeps the duty. | Who is next, and who is on duty when |
| **Only the authority for a fact settles it.** That is the one part that changes the fact and records the result. Its answer counts for the exact request that it names. A receipt, a model's text or a second copy of one report settles nothing. | The authority for each fact. For each result, what it proves and what it doesn't |
| **Silence means unresolved.** A passed reply deadline ends the waiting. It doesn't say that nothing happened. Ask with the original key, and start nothing that competes with the first request while it can still take effect. | What people see while it is unresolved |
| **Save the key and the exact terms before the first send.** The key is the name of this one request. Every repeat and every later question uses it. | What belongs to the terms: the thing, the party, the cutoff, the version of the policy |
| **Check the caller, then look for a recorded result, then check the rest.** The same key with the same terms gets the recorded answer, even after the cutoff. The same key with other terms is refused. | How long results are kept. A repeat after that counts as a new request |
| **Check, change and record in one step.** Every route that can change the fact goes through that step, imports and admin tools too. | The operation, and all the routes |
| **A proposal gives no rights.** One award is live for each task. Only the awarded party may act, on its terms and before its cutoff. | Whether a proposal binds the party that made it. In the classic Contract Net it does. If yours doesn't, the right to act starts when that party accepts the award |
| **A second award needs proof that the first is over.** It had no effect, and it can't have one later. Two things can stand in for that proof: protection against duplicates that covers both routes for as long as either can act, or a decision by the owner that a duplicate is better than a gap. | Which of the three it is |
| **Share what the next decision needs, and no more.** Private details go to the awarded party, after the award, through an access path that checks and logs. | What the question, the proposal and the award contain. When the right to the private details ends |
| **Change the means, keep the duty.** Only an event that changes what is possible reopens a plan. What the old plan may have set in motion still has to be settled. | The events that reopen a plan |
| **An open case keeps its terms.** A new policy applies to new cases. An open one is settled under the terms and the version that it was accepted under. | How an old message is read. Whether an open offer can be taken back. If it can, the authority puts that in order with the use of the offer |
| **Promise progress only with its conditions.** "Never two awards" can hold while every reply is late. "Settled by nine" needs working timers and storage, a holder on duty, and an answer from the authority. Without that answer, promise an honest "unresolved" by nine. | The conditions, next to each promise |

## Steps

The need and the options
1. **List the choices.** For each point in the flow, write who can refuse, start or pick another way, from which facts, and with which right. If the list is empty, stop here.
2. **Draw the workflow at its best.** Give it the same facts, rights, times and parallel questions. Walk the same cases through both. Go on only with the part where the workflow falls short.

The shape
3. **Write the dependencies.** Name who relies (the depender), on whom (the dependee), for what (the dependum), and what goes wrong when it fails. Do it first without the system, then with the system as one more party.
   - Say what kind it is. A goal leaves the other party free to pick the means. A plan names the means.
   - Take on only what the system can keep. It can keep "each waiting customer gets an offer and a true status". It can't keep "each gap gets filled", because others may decline.
   - Write what both ends must be able to do. One has to save the request and its key. The other has to answer questions about it later.
4. **Split the goals.** AND needs every part, and OR needs one. For each branch, ask what else has to work. A message with a link is worth little while the page is down.
5. **Turn each softgoal into a rule that the owner agrees to.** "Fair" can become "the earliest request that qualifies goes first".
6. **Write a role schema for each role** before you choose what plays it: purpose, activities, permissions, protocols, safety (what must never happen) and liveness (what has to happen in the end).
7. **Write the rules that span roles.** Beside each one, name the operation that enforces it and each route that has to use it.
8. **Choose who can talk to whom. Then choose who decides.**
9. **Write each protocol from both ends.** Draw the good run. Then break it: the reply is lost, the request is late, the message comes twice, the answer belongs to an older case, a party takes its proposal back, the holder is gone.
10. **Count back from the cutoff** to the last useful award. Hold it against the time that answers take. The authority's own clock decides, at the moment of the change.
11. **Give each reply and each timer a plan at the receiving end:** trigger, condition, data, action and visible result. A message without a plan is a hole in the design.
12. **Try to merge roles on paper.** Keep a split only when a right, a duty or a useful choice would be lost.
13. **Choose the mechanisms and the deployment,** each for its own reason.

The agreement
14. **Walk the broken runs through with the owner.**

If the owner names a method, follow its own order and keep its parts recognizable:

| Named | Its parts, in order | What has to survive |
| --- | --- | --- |
| Tropos | **Early requirements:** the parties, their goals and their dependencies, without the system. **Late requirements:** the system as one more party. **Architectural design:** its subsystems, the capabilities, and which agent type gets them. **Detailed design:** the goals, beliefs, messages and plans of each agent | The line from somebody's goal, through the dependency, to the capability |
| Gaia, early form | **Roles model:** the role schemas. **Interaction model:** the protocols. **Agent model:** the agent types, and how many of each. **Services model:** what each service takes and gives, and what holds before and after. **Acquaintance model:** who can contact whom | These five models and their assumptions: stable roles that work together, and few agent types |
| Gaia, extended form | **Environmental model:** what can be seen, changed and used up. Preliminary roles and interactions. **Organizational rules. Organizational structure:** its topology (who can talk to whom) and its control regime (who chooses). Then the finished roles, interactions and services. An agent model only where roles are fixed | The environment, the rules and the control, each written down as a choice. How parties are admitted, held to the rules and regrouped at runtime is still yours to design |
| Prometheus | **System specification:** goals, scenarios, functionalities (groups of behavior), percepts (what comes in) and actions (what goes out), until no scenario lacks anything. **Architectural design:** agent types by shared data, messages, protocols and a system overview. **Detailed design:** the capabilities and plans of each agent, with trigger and context | The three levels agree. Each message in the overview has a sender, and a plan that handles it |
| BDI | How an event picks the relevant plans. How the current facts decide which of them apply. What survives an interruption. What makes the agent think again | All four. Fields called "belief" and "intention" aren't enough |
| Contract Net | **Announcement:** the task, who qualifies, what a bid must contain, and when it ends. **Bids. Award. Report.** Manager and contractor are roles for one task | Whether a bid binds. A receipt for a message is never an acceptance |

With any of them, the language, the deployment, the number of workers and the notation stay free. An event handler can carry out a plan.

## What to write in the design

| Where | What |
| --- | --- |
| HLD | Why these participants, the workflow that you held against them, and what would reverse the choice. The dependencies. The rules that span roles, each with the operation that enforces it. Who can talk to whom, and who decides |
| SDD, or the HLD when there is none | The role schemas, the protocols, the times and whose clock counts, the local plans, and the runs that have to come out right |
| Design entry | What must stay true: the goal, the choice, what the part may read and change, its safety, its liveness with the conditions, what counts as proof, and who holds an open case. Its line "Details" says where the protocols and the times are, because the developer builds from them |

For each exchange, write its purpose, who starts it, who answers, what goes in and what can come back. Then write what each side may conclude, and what it may not. "Accepted for sending" doesn't mean "arrived".

When a live exchange changes, write this too:
- the new promise, and who approved it
- the roles and messages that it touches
- how the open cases end
- what people who are already in it get: only what they agreed to before, until they agree to more
- how a message without the new field is read: as exactly what it meant before
- what gets switched on first. The check goes into all routes before the first new case
- how to stop: pause new cases, and keep the authority and the inquiry for the accepted ones

## What to look for in a plan

- It lists all routes to the protected fact, and each one goes through the authority. Ask about imports, scripts and admin screens.
- It saves the key and the terms before the first send.
- It looks for the recorded result before it checks the cutoff or a version.
- A timeout leads to a question with the same key. It never leads to "declined", and never straight to another party.
- Each reply has a handler. Look for the answer to the later question. It is often a different message than the first reply.
- A handler finds its case by the key in the message. It never takes "the current case".
- What it shows as current comes from a fresh read. A recorded result says what happened then.
- A worker that has lost its case is refused when it writes.
- Only the awarded party fetches private details, and only after the award.
- It says what the other side can prove, how long it remembers a key, and what the code does when it can't tell.
- The tests let two real writers compete on the real storage. A model in memory is welcome, but it can't show that.

Send the plan back when a new "agent" has no choice, or when each role gets its own process without a reason.

## Watch for

- **Agent in name only.** It passes each message on. Take it out on paper. If no check, rule or option is lost, leave it out.
- **An unfair test.** The agents win because they got facts, rights or parallel questions that the workflow didn't get.
- **Counting copies.** Two copies of one approval are one approval. When a policy needs two approvals, match the issuer, the scope and the version of the policy.
- **Every part right, the whole wrong.** Each participant kept its own rules, and one route around the authority broke the shared one.
- **A local guard for a shared thing.** Two depots each guard their own shelves, and both plan the same van. What two places share needs one guard for both. And the same label in two places doesn't make it the same thing.
- **Everyone falls back on a timer.** Each party acts after its own timeout, and the task gets done twice.
- **Waiting for the best bid.** The last proposal comes after the last useful award. Taking the first one that is good enough saves the window. It doesn't give you the cheapest one, so don't promise that.
- **Restless or stubborn.** A participant that thinks again at every message never finishes. One that never thinks again keeps sending requests that can't succeed.
- **Expiry that closes too much.** An expired offer ends new attempts. The question about the old attempt stays open.
- **Now instead of then.** A record can look untouched although the request did take effect, because a later change put it back. Only the answer for the original key tells.
- **A new approver treated as a new route.** One more party that can do the work changes the list. One more party that has to say yes changes the rules.

## Example

A parcel service brings missed parcels back the same evening.

**First version: no agents.** Two couriers work under contract, and the first who can make it gets the trip. A workflow asks both at once.

**Later version: the couriers are participants.** Thirty self-employed couriers start and stop during the evening. They refuse, and they propose other times from routes that they keep to themselves. The coordinator stays a workflow that holds each case. The handout desk stays a plain service. It is the authority for who has a parcel.

| Role schema | Redelivery coordinator |
| --- | --- |
| Purpose | Bring one missed parcel to its recipient this evening, or say truthfully that it didn't work |
| Activities | Pick the couriers who qualify. Take the first proposal that is good enough. Follow up an open award |
| Permissions | Read the size and the district. Write the case. Ask the desk to register, close and report an award. Never read the address |
| Protocols | AskCouriers, Award, CloseAward, ReadHandout, HandOverCase |
| Safety | One live award for each parcel. "Handed out" only from the desk's record |
| Liveness | By 19:10 the case is awarded or given up. An award without an answer is with the night desk by 19:30, as unresolved. This needs working timers, saved cases and somebody at the night desk |

**The times.** The window ends at 20:00. The drive takes up to 40 minutes, and getting to the desk takes up to 10. So an award at 19:10 is already too late, and the last useful one goes out before that. The coordinator asks at 18:50. Courier A answers in 5 minutes, courier B in 25.

| Way of asking | Award at | Result |
| --- | --- | --- |
| B first, then A after B has declined | 19:20 | Too late |
| Both at once, and wait for both | 19:15 | Too late |
| Both at once, and take the first that is good enough | 18:55 | In time |
| A directly, because A is known to be good enough | 18:55 | In time, with less to build |

So bidding earns nothing on this evening. It earns its place when only B or a new courier can make it, and nobody knew that beforehand.

**The lost reply.** A gets the award, and nothing comes back. Perhaps A already has the parcel. Perhaps the award never arrived. The coordinator sees the same silence in both. Courier C could step in with an award before 19:10. So at 19:05 the coordinator asks the desk to close A's award. Either the desk answers "handed out at 18:58", or it closes the award and refuses it from then on. Only the second answer lets C have an award.

## Done when

- Each participant has its choice, its goal and its rights in writing. The design says what the workflow would miss without it.
- Each rule that spans roles names the operation that enforces it.
- Each message and each timer has a plan at the receiving end.
- Each broken run comes out right, or it ends as "unresolved" with a holder.
- The last useful award is worked out, and the answers arrive before it.
- The owner has agreed to the consent steps, to the rule for each softgoal, and to what is worse: twice or not at all.

## Then open

- `cache/domain/which_one_fits_modelling_autonomous_agents.md`: it's still open whether a workflow is enough.
- `cache/contracts/service_oriented.md`: the contracts of the plain services around the participants.
- `cache/describing/state_machines.md`: the states and legal moves of one participant.
- `subjects/rules_that_must_never_break.md`: the protected write.
- `subjects/what_happens_when_it_fails.md`: lost replies and late requests.
- `cache/language_models/what_it_remembers.md`: a language model plays a role, and its case outlives the conversation.
- `cache/risk/formal_specification.md`: requests, closures and handovers can come in too many orders to walk through by hand.
