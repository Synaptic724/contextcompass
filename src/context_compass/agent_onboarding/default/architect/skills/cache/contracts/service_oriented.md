# Service-oriented design: design version

Purpose
- Decide what the system offers, to whom and on what terms, and which part answers for each promise.

Use it when
- Several consumers need the same capability, or a capability belongs to somebody else, such as an outside provider.
- A rule must hold whichever screen, job or partner acts.
- Two places in the code decide the same thing.
- Sensitive data needs one way in, with one policy and one log.
- Another company's software will call this system.
- The owner says "services" or "SOA".
- You work out the design of an existing system. If it has more than one consumer, or depends on somebody else, it has services already, whether or not anyone designed them.

## Don't use it when
- There's one screen over one database, and no outside provider.
- The rules are simple and belong to one screen.
- Everything changes together, and rarely.
- One or two developers serve one consumer. A short list of modules is enough.
- Nobody has time to keep the record true. A stale record misleads people.
- Reuse is the only reason, and the other users don't exist yet. A service that's built for reuse and used once costs more than a function.
- It's clear which services exist, and only their interfaces need care. Contract-first design is the smaller choice.

The plain way is direct integration: build the screens that people need over the database, and connect an outside provider right where it's needed. That's the right start for a lot of software.

If the project has locked this method and it fits badly, say so once, with the reason. The owner decides. Until then, don't bend a rule quietly to meet another goal, such as speed. Propose a change to the design.

## Ask first
Find out what "services" means here. Four things go by that word:
- parts of a system that make clear promises to their consumers, which is this method
- a set of terms for describing who offers what, which this method uses
- separate programs that are deployed on their own (microservices)
- a company-wide setup with web services, a registry, a service bus and a governance board

This method doesn't decide how many programs there are, whether a call crosses a network, or how the code inside a service is built.

Then ask the owner.

| Ask | What the answer decides |
| --- | --- |
| Who needs this, and what are they trying to get done? | The consumers and the use cases |
| What are you trying to achieve, and which number will show it? | A goal, its measure, and the service that has to supply the number. This finds services that nobody drew |
| What do you have already: systems, providers, files, nightly jobs? What goes wrong with them? | What to reuse, and the failures that the contracts have to cover |
| Who may do this for whom? | A policy. It isn't a reason for a second service |
| Who outside the application will rely on it? | Whether it's exposed, and to whom |
| After a "yes", what may the other side count on? What may it not count on? | The effect, and the line about what isn't promised |
| If no answer comes back, which is worse: doing it twice, or not at all? | The rule for an unknown outcome. Only the owner can choose it |
| If this stops halfway, who should notice, and what makes it right? | The owner of the whole outcome |

## What it costs
| | Service-oriented design | Direct integration (the plain way) |
| --- | --- | --- |
| Changing it | The inside of a service changes by itself. A shared contract changes for all consumers at once, so you need their list | Easy while it's small. Each new consumer or provider adds a connection, and rules get copied into several screens |
| Testing | Each service alone, then together, with a contract check for each consumer | Fewer seams. A rule that lives in several places is hard to test |
| Speed | Coarse operations keep the calls few. Inside one program they cost almost nothing. Many small calls can hurt badly | No extra layer |
| Security | One way in, with one policy and one log | Each screen checks for itself, and one missed check is a leak |
| Effort | Interviews, decisions about exposure, and a record that someone keeps true | Little process. What people know stays in their heads |
| Time | A slower first release. Faster changes later, if the boundaries are right | The fastest first release. Later changes slow down as the connections multiply |

The method doesn't need a registry, a bus or a board. A small team does the same things on a smaller scale: a list of services, a version on each description, and a look at every changed description before a release.

## How it shapes the parts
**A service is a promise, not a program.** A capability is the ability to get something done. A service is how others may use it, on stated terms. A module inside one program can be a service. Provider and consumer are roles, so one part can be both.

**Operations that act on the same facts under the same rules belong in one service.** Then one provider can keep the rule. Nobody can measure "coarse-grained", so go by who owns the facts, and by the effect. In a parcel service, finding a time window, booking, moving and canceling a pickup all act on one fact: how full each window is.

**Stop splitting when a step is no longer somebody's goal.** "Check that the van has room" is a step inside "Book a pickup". As an operation of its own, it moves the rule into every consumer.

**Tell two kinds of effect apart.** Some operations only give information. Others change facts that people rely on. A question can be asked again, and answered from a copy. A change is decided by the part that owns the fact, and a repeat can do it twice.

**When a rule or a reader needs facts from another service:**

| What it needs | What to do |
| --- | --- |
| The facts at the moment of the decision | The service that owns the rule asks the other one through its interface. The other one never decides |
| The facts often, or while the service that owns them is down | Keep a copy that the other service's events feed. Write down how old it may be. The copy never decides what that service decides |
| A report across services | Read through the interfaces, or from a reporting copy. Never read the tables |
| Facts from two services that must change together, in one transaction | The line between them is probably wrong. Put those facts in one service |

**What varies is data or policy, not another service.** Customers book for themselves online, and clerks book for others at the counter. That's one operation with two policies.

**Stateless is about conversations, not about data.** A service can own plenty of business state. It shouldn't keep a half-finished choice that only one caller's next call can use. That stays on the screen, or it travels in the request. A hold or a quote is different. It has its own identifier, an end time and rules, so it's business state, and the service owns it.

**Decide about exposure for each candidate and each audience.** A candidate is exposed when a party outside the application depends on it through a published description. A party is a person or an organization, such as a customer, a clerk or a provider. The code of another service in the same application isn't one. Four questions help:
- Traceable: does it lead back to a goal?
- Stateless: can each request carry everything that it needs?
- Discoverable: does it have a clear interface, and a description for outsiders?
- Reusable: does it serve more than one process?

They prompt a judgment. They aren't a score. An operation with one caller is still exposed when an outside party has to reach it. One that every service uses stays internal when no outsider needs it. Then choose the level: expose now (to everyone, or to one named partner), later, inside the organization only, or not at all. A new audience is a new decision, even for a service that's already exposed.

**Choose how a process across services is coordinated.** Let one coordinator direct the steps when they have to be undone together, or when money moves. Let the services announce and react when the reactions are independent and may lag. Either way, the process goes through the service that owns the rule. A waiting customer who accepts a freed window books through the same operation as everybody else, and can still be refused.

**How a service comes about is one decision. Where it runs is another.** You can build it, turn part of an old system into it, wrap an old system, buy it, or subscribe to a provider. Wrapping is often not enough. It's usually better to turn a well-chosen piece of the old system into a component than to break up all of it. Then decide on the deployment. All services can run in one application, and there are good reasons for that: one transaction can hold a rule, and one team makes one release.

## Rules
The coding version has the same rules under the same numbers.

1. **Every exposed service traces to a need.** It names its consumers, and links to a goal or a use case. One that has neither is removed or stays internal. Why: services that nobody needs are costly to manage.
2. **Every service has one provider that answers for it:** for its description, its behavior and its failures, even when others do part of the work. Why: otherwise a wrong promise or a failure belongs to nobody.
3. **Every exposed service has a description.** It says what the service does and with what effect, how to use it, which policies apply, and what isn't promised. Why: consumers rely on whatever they can see, even on accidents.
4. **Consumers rely only on the interface and the description.** They never read the provider's tables or import its private code. Why: then the provider can change how it works, and nobody else has to change.
5. **Each service owns its data.** No other service writes it. Others ask through the interface. Why: a second writer brings a second and weaker copy of the rules.
6. **Every decision about exposure is recorded:** for whom, at which level, and why. That includes the candidates that were turned down or put off. Why: whoever comes later can see that it was decided, and for which reason.
7. **Every contract covers failure:** what a refusal means, what an unknown outcome means, and what the consumer may do next. Why: after a lost reply, a consumer that knows only "yes" and "no" has to guess, and both guesses can hurt.
8. **A contract changes in the design first.** Its consumers are listed, and the change is checked against each of them before it ships. Why: all consumers usually share one running service, so a change reaches them all at once.
9. **The check and the change are one operation of the service that owns the rule.** A consumer may look first, but what it saw decides nothing. Why: between the look and the change, another consumer can get the same yes.
10. **Every outcome that spans services has one owner.** It notices when the process stops halfway, and takes the step that makes it right. Why: each step is already committed in its own service, so nothing rolls back by itself.
11. **A new outcome breaks every consumer that takes the unexpected for a success.** Version the behavior, not only the fields. A new field that consumers may ignore is usually fine. Why: all the fields can stay the same while the meaning changes.

These can vary without leaving the method: one program or many, the technology of the interface, a registry, a bus or a board, the level of exposure, and the size of a service, as long as operations on the same facts under the same rules stay together.

## Steps
These are the three steps of SOMA (Service-Oriented Modeling and Architecture). An owner who names it expects all three.

Identification: find the candidates, from three sides
1. Top-down (domain decomposition): split the business into areas, processes and use cases. Each use case is a candidate.
2. Bottom-up (existing asset analysis): list the systems, providers, files and jobs that exist. For each one, write down who owns it, what it offers and what can go wrong.
3. From the goals (goal-service modeling): write down each goal, its measure, and the service that supplies it. A measure that no service can supply is a gap to record, not a reason to drop the goal.
4. Use all three. Bottom-up alone gives you services in the shape of the old interfaces. An agent that starts from the code tends to propose one for each class or table.
5. Write down how each candidate was found, and what differs between cases of the same thing.

Specification: decide what each one promises
1. Decide about exposure, for each candidate and each audience.
2. Group the operations into services, and say which facts each service owns.
3. Add the operations that no use case named: reads, withdrawals, and calls between services. Each one needs its own decision about exposure.
4. Write a description for each exposed service.
5. For each process across services, name its owner, how it's coordinated, and what happens when it stops halfway.
6. For each outside provider, write down the terms that you rely on.
7. In the SDD, say what sits inside a service: the component that consumers see, the ones that do the business work, and the ones for security, transactions and messages. Only the first one is visible.

Realization: decide how each one comes about
1. Choose how to get each service, and the part that owns it. Write down the option that you rejected.
2. Follow each service back to a goal. If you delete a goal, see which services lose their reason.
3. Decide on the deployment, by itself.

To change a contract that others use
1. List its consumers from the design, and what each one relies on.
2. For each consumer, compare the outcomes that it handles with the ones that it will now meet. Some won't have to change. A new outcome "held until it's paid" doesn't touch a part that hears only of finished bookings.
3. Change the consumers in the same release together with the service. For an outside consumer, keep the old behavior until it has moved. Don't send it an outcome that it hasn't said it can handle. What it gets instead is for the owner to decide.
4. Say what happens to data that exists already.
5. Write down the options that you rejected, and how the result will be checked.

Some changes reopen the whole list of services. When a second site opens, ask first whether a rule spans both sites. If it does, keep one service for both.

## What to write in the design
- **In the HLD:** each goal with its measure, each service with the facts that it owns, the decisions about exposure, each process across services with its owner, and how each service comes about.
- **In the SDD of a service:** its description.
- **In the design entry of a part:** what must stay true, such as "Only Pickups decides whether a window is full" and "Nobody else writes pickups". Say where the description is. Name this method there. The project manager copies it to the design ticket, and that opens the versions of the other roles.
- **For each outside provider:** the terms that you rely on, the date when you read them, and each gap between them and what you need. Add the account, the limits and the privacy rule that apply. Say for each direction how one side reaches the other, because replies can fail while your own calls work.

Keep four things apart. When someone says "we have a contract", ask which of the four they have.

| | What it is | How it fails |
| --- | --- | --- |
| Description | All that's needed to use the service, with its effects | If it's vague, consumers guess what "booked" means |
| Interface | The actions, the information and their order | It can be perfect while nobody knows what an answer means |
| Policy | A condition that one party sets and can enforce | The other party never accepted it |
| Contract | An agreement between parties that can be measured | If nobody can measure it, nobody can check it |

A provider's published terms are its policy. They become a contract when you have accepted them and both sides can measure them. For a policy, write down who set it and how it's enforced. For a contract, write down the parties and what's measured.

| Part of a description | Example: Pickups, version 1 |
| --- | --- |
| What it does, and the effect | Finds open windows and looks up pickups: information only. Books, moves, cancels and marks as missed: a change. "Booked" means that the stop is on the van's list and the place is taken |
| What it doesn't promise | It sends no messages. A list of open windows can be out of date a second later. Only a booking decides |
| How it's reached | By customers, clerks and drivers through the web application. By Notices inside the application |
| Information | A request has a key, a customer, a window in local time, and the channel. The answer is "booked" with a reference, or "refused" with a reason: no place left, address outside the area, unknown customer, or key reused |
| Order of the actions | A move is one step, so a customer never holds two windows or none. A canceled pickup can't be moved |
| Repeats | The consumer makes the key, one for each thing that it wants done. The same key with the same details gets the first answer again. With other details, it's refused. Keys are kept for seven days, for each consumer separately. A refusal from before any work began, such as an invalid request, isn't saved |
| Events | Pickup booked, moved and canceled. Each one can arrive twice |
| Policies | Customers book only for themselves. Clerks book for any registered customer |
| Quality | 95 of 100 bookings are answered within a second, with up to five calls a second from each consumer. It's measured inside Pickups, from the call to the reply |
| Consumers | The web page and the counter screen (find, look up, book, move and cancel). The drivers' page (marks as missed). Notices (cancels after a text reply, and receives the events) |

The line about repeats has to answer six questions for every operation that changes something: who makes the key, what a repeat gets back, what happens when the details differ, how far the key reaches, how long it's kept, and which answers aren't saved.

When outside software calls the service, add three things: how its calls are authenticated, the contract version that each request has to name, and published types or examples for every outcome.

## What to look for in a plan
- It writes only the data of its own service. Jobs and imports go through the interface too.
- Each rule is checked inside the operation that makes the change. No consumer asks "is there room?" and then books.
- Every outcome is handled by name, including "refused" and "unknown". Nothing counts as a success only because it isn't a refusal.
- A retry keeps its key. The plan says who makes the key, what a repeat gets back and how long the key lasts.
- Each new operation has a consumer, a goal and a decision about exposure.
- A changed contract comes with the list of its consumers, and says which ones change.
- No outside provider is called inside a transaction. Its outage would stop the core work.
- What the plan expects from a provider is in the provider's terms.
- A process across services says who looks for stalled cases, and when.
- "Service" hasn't turned into a separate program, unless the design says so.

## Watch for
- **A service for every table or function (service proliferation).** Many are named after tables or technical steps, and few trace to a goal.
- **A copy for each application (silos).** The web page and the counter screen each have a booking service. Two places then decide whether a window is full.
- **A service that no part owns (componentless).** Its code writes into the data of several services.
- **Chatty services.** A consumer needs many small calls for one goal, and puts the rule together by itself.
- **Technology taken for the design.** The design names protocols and products, but no consumers and no effects.
- **The wrong effect.** "Sent" means that the provider took the message, not that the customer knows. "Accepted" isn't "done".
- **A number that doesn't measure the goal.** Messages sent don't show that fewer pickups are missed.
- **Terms taken for an agreement.** The design relies on something that the provider never confirmed.
- **A second provider as the answer to silence.** It can't know whether the first message went out. A substitute also has to meet the whole obligation, such as receipts and a status that you can still ask for later.
- **Speed measured on one side.** The provider's numbers and the consumer's can both be right while the whole is too slow. Say where each measurement starts and stops, and test the whole path with both sides present.
- **"It's loosely coupled."** Nobody can check that. "Notices keeps working when Pickups changes its storage, because it reads only the events" can be checked.
- **A principle that's pushed too far.** They pull against each other. The more consumers share a service, the more of them one change hits. A very coarse operation suits only one process. A description that everyone can find also helps the wrong people to find sensitive data.

## Example
A parcel service. Customers book a pickup online, and clerks book at the counter. A text provider passes on the replies to messages. A window can't take more stops than the van has places.

The goal is fewer missed pickups. Its measure is the number of missed pickups in a week. So somebody has to record a missed pickup, and no use case had named that.

| Candidate | Who outside relies on it | Decision | Why |
| --- | --- | --- | --- |
| Book a pickup | Customers and clerks | Expose | The one place that decides whether a window is full |
| Set the windows of a van | Planners | Inside the company only | Only its own staff need it |
| Record a text reply | The text provider | Expose to that one partner | It has one caller. It's exposed so that the provider can reach it, not for reuse |
| Load the nightly van plan | Nobody | Don't expose | A job that calls "Set the windows". It doesn't write the tables |
| Log who saw contact details | Nobody | Don't expose | Other services call it, but no outsider does |
| Mark a pickup as missed | Drivers | Inside the company only | Found from the goal. Pickups records it, because it owns the status |
| Report missed pickups | The manager | Later | At first, the manager can count them on the day's list |
| Book from a shop's own software | Partner shops | Later, as a decision of its own | It's a new audience. It needs authentication, and a version in each request |

| Service | The facts that it owns |
| --- | --- |
| Pickups | Pickups with their status, and how full each window is |
| Routes | Vans and their windows |
| Customers | Contact details. It's the only way in, and every read is logged |
| Notices | Which messages are due, sent, failed or unknown |
| Access log | Who saw or changed contact details, and when |
| Counter | None. It reads the day from Pickups and the names from Customers |

All six run in one application. With one screen left and no text provider, screens over the database would do. With separate teams that share services, or with a partner that books by itself, the design would get heavier.

## Done when
- Every exposed service has consumers, a goal, an owner and a description.
- Every fact has one service that owns it.
- Every contract says what "refused" and "unknown" mean, and what a repeat gets back.
- Every process across services has an owner, and an answer for stopping halfway.
- The candidates that were turned down or put off are written down, with the reason.
- The owner has decided the policies, and which is worse: a duplicate or a gap.
- Somebody who reads only the design can find each service, its consumers, and what a change would touch.

## Then open
- `cache/contracts/which_one_fits_interfaces_across_teams.md` - when contract-first or component-based design might be enough
- `cache/contracts/contract_first.md` - to agree on the messages before either side is built
- `cache/contracts/component_based.md` - to decide how a service is built, packaged and replaced
- `cache/contracts/event_driven.md` - when services announce facts to each other
- `cache/deployment/which_one_fits_modular_monolith_or_microservices.md` - to decide how many programs there are
- `cache/domain/domain_driven.md` - when one word means different things in different areas
- `cache/dependencies/hexagonal.md` - to keep outside systems behind interfaces that the service owns
- `cache/failure/resilience.md` - when a provider can fail or go quiet
