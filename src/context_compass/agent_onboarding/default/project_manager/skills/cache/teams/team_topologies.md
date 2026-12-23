# Team Topologies: planning version

Purpose
- Shape the teams, and how they work together, so that most changes reach users without one team waiting for another.

Use it when
- Most changes need several teams, and they wait at the same boundary every time.
- A team says that it cannot keep up, or a new area of work is about to land on it.
- Somebody wants to form, split or rename teams, or to give every developer a service.
- Nobody can say who owns a part, or whom to call about an interface.
- The owner asks for Team Topologies, a platform team or stream-aligned teams.

## Don't use it when

- **There is one team.** With up to about eight or nine people and one main area of business, the plain way is enough: one team, one application, and boundaries inside it that design and checks protect. Take the four tools for one team below, and don't invent teams.
- **Most of the system is bought.** Then most of the others are suppliers. The Conway map, the supplier records and a load check of the team that builds are all that helps. Contracts with suppliers are another subject.
- **The goal is a new org chart, fewer people or somebody's territory.** A reorganization that names people or budgets, and no flow of changes, does harm. Say so.
- **The teams cannot deliver on their own yet.** Continuous delivery, test-first development and software that is easy to run come first. Without them, well-drawn teams still release together, by hand.
- **Changes seldom cross specialties.** When the work on a stable product mostly stays in one layer, teams by specialty do well. Their members learn from each other, and rare experts are used well.
- **Nobody will pay for it.** It takes broader skills in every team, and a platform that is run as a product. The reorganization itself disrupts the work.
- **Somebody expects a quick effect on a rigid system.** New team boundaries make a design more likely. They cannot force it, and they work slowly.

## Ask first

| Ask | What the answer points to |
| --- | --- |
| How many teams are there, how many areas of business, and how often do changes come? | One team: the four tools. Several teams, several areas and frequent changes: all of it. More than about fifty people: shape the groups of teams too |
| Which changes are planned, and which teams does each one need? | Mostly one team: leave the teams alone. Several: look at the boundary before the change starts |
| Which parts and interfaces do we want, and why? | Nobody knows: the architect and the owner settle that first. Teams come second |
| Can the owner change who works on what? | Yes: shape the teams after the design. No: change the design where it fights the way people really talk |
| Can each team release alone? Who has to approve? | A board that meets once a week sets the pace for every team. New teams do not change that |
| Does each team feel able to respond in good time? | A "no" counts for more than any score |
| Which interface has nobody to talk to on the other side? | Open a channel, or depend only on what is published and test that |
| Is there a skill that is too rare to put into each team? | A complicated-subsystem team or an enabling team. It is no reason to go back to a team for each layer |

## The rules that make it what it is

### The software follows the talking

**Conway's law: a system tends to take the shape of the communication between the people who design it.** It is about who really talks to whom, whatever the org chart says. Where two groups do not talk, nobody agrees on the interface between their parts.

There are three answers to it:

- **Ignore it.** The law works anyway, and the shape of the organization wins over time.
- **Accept it.** Check the wanted design against the way people talk now. Change the design where the two fight.
- **Turn it around** (the inverse Conway maneuver). Shape the teams so that the design you want is the one that they would build anyway.

So a decision about teams is a decision about the architecture. Settle the design first. Then shape the teams after it, with the technical leads at the table.

Plan for a lot of talking inside a team, some between a few pairs of teams, and little between the rest. When everybody has to hear everything, the system gets tangled too.

The law does nothing for the boundaries inside one team's application. A service for each developer does not help either. Three developers who talk every day are still one team. They would pay for network calls and versioned contracts, and gain no independence.

### Teams and ownership

- **Work goes to a team, never to one person.** A part that only one person can change stops when that person is away.
- **Exactly one team owns each part, and also runs it.** Other teams use it and can propose changes. Only the owning team makes them. When one team builds a part and another one runs it, the part has two owners and a handoff.
- **Keep teams together, and bring the work to them.** People need from two weeks to three months or more to work well as a team. A team that ends with its project throws that away.
- **A team is about five to nine people, and a group of teams stays under about fifty.** Above that, trust breaks down.
- **Each team publishes a team API:** everything that others need to work with it.

### Load

**A team owns no more than it can hold in mind.** Above that, it stops working as a unit, and each member only tries to finish their own tasks. There is no formula. Use these, in this order:

1. **Ask the team, without blame,** whether it can respond in good time to what it is asked to do.
2. **List its domains.** A domain is an area of the business in which one team makes the decisions. Call it simple when the path is clear, complicated when it needs analysis and a few tries, and complex when it needs experiments and discovery. Compare the domains in pairs.
3. **Check four rules of thumb:**
   - One domain belongs to one team. When a domain is too big, split it first, and give each piece to one team.
   - A team of seven to nine people can hold two or three simple domains.
   - A team with a complex domain has no other domain, not even a simple one.
   - No team has two complicated domains. Split the team instead, when it has the people.

The rules do not say how many simple domains fit beside a complicated one. The team says that.

For a smaller team, read the numbers as upper limits and expect less. The team's own answer wins over the rules of thumb. Specialists may find simple what others find complicated. A link to an outside system counts with the domain that uses it, until a platform offers it as a service.

Never count lines of code, because they do not show how hard a problem is. Never rename or split a domain only to pass the check. More teams on a part that is too big do not share its load.

Load comes in three kinds, and each one has its own cure. Manual steps and awkward tools are extraneous load: automate them away. The craft itself is intrinsic load: lower it with training and better choices of technology. The business problem is germane load: keep room for it, because the value is there.

### Four team types

| Type | Exists to | Owns software? | Works with others by | It has drifted when |
| --- | --- | --- | --- | --- |
| Stream-aligned | Carry a flow of changes to its users from end to end, and run the result | Yes | Using platform services, and collaborating for a while when something is new | It waits for other teams on most changes |
| Platform | Take load off the stream-aligned teams, with services that they use without asking | Yes, the platform | X-as-a-Service | Teams file tickets and wait, or find a way around it |
| Enabling | Teach a skill that the stream-aligned teams lack | No | Facilitating, for a limited time | It does the work itself, without an end |
| Complicated-subsystem | Look after a part that needs rare expert knowledge | Yes, that part | X-as-a-Service, after a time of collaboration | The part is an ordinary component |

- Stream-aligned teams are the main type. A stream is a steady flow of work for one product, one set of features or one group of users. The other types exist only to take load off these teams. Add one when a stream-aligned team carries too much, and not before.
- Don't invent types or mixes. When a team behaves like none of the four, write it down as undefined. A new name does not change how it works.
- A platform has just enough in it for the teams that use it. That is called the Thinnest Viable Platform.
- An enabling team coaches. It does not dictate technical choices.
- A complicated-subsystem team earns its place when it costs less than an expert in every team. That can be true even when only one team uses its part.
- Suppliers get no team type. They are services that the team uses.

### Three interaction modes

| Mode | Fits when | Ends |
| --- | --- | --- |
| Collaboration | Two teams have to find something out together, such as a new interface or an unclear boundary | When they have found it out, usually within a few weeks. Then one serves the other, or they stop |
| X-as-a-Service | One team needs something that is well understood and ready to use | It goes on while it is used. The provider runs it as a product |
| Facilitating | One team lacks a skill, and another one can teach it | When the helped team can work alone, within a few weeks |

- Every pair of teams that works together has a named mode and a written purpose. Collaboration and facilitating also have an end date, and a test that says when they are over.
- **A team has one collaboration at a time.** It loads both teams, and slows their delivery while it lasts.
- When nobody knows which mode fits, collaborate for a short, stated time. Decide on that date.
- **A stream-aligned team generally does not serve other teams directly.** It would be pulled between its own users and theirs. Offer the service through a platform. A narrow and stable contract can be an exception. Write down the reason, and what would reopen it.

### What stays open

The number of teams, their exact size, how long "a few weeks" is, one platform team or several, the class of each domain, and how you draw it all. Whether a boundary between teams also becomes a separate deployment is a design decision of its own.

## How to run it with this team

### What "team" means here

- The owner and the four roles are one team, however many agents they use. An agent is not a team, and it never owns a part.
- Work goes to the team here too. An agent loses its memory, so a part that only one conversation understands has no owner. Write down what the next worker needs.
- The size of a team, and the time that it needs to grow together, are rules about people. No such numbers are known for agents.
- The load that counts is on the people who check and decide. Agents may put more changes through them. Count the agents' work that somebody has to understand and answer for.
- Some people treat an agent's limited context like the load on a team. That is an idea to try out, and no rule yet.
- A platform with interfaces that are written down well enough for an agent may take load off people and agents alike. Try that before you count on it.
- An agent can propose a change to the teams, and work out its effects. Only the owner accepts it.

### With one team: four tools

1. **Conway map.** Make one row for each part: who designs it, what it depends on, and how the two groups talk. Look for an interface with nobody to talk to. Open a channel there, such as a support contract or a named contact. Or depend only on what the supplier publishes, and test it.
2. **Load check.** Do it before a new domain arrives. A team that is too small to split has two answers. It makes the new domain simpler, for example by buying the hard part. Or it first removes other load, such as a manual step.
3. **Team API.** Write down what the team offers, how it announces changes, its how-to guides and its working rules. Add how to reach it, how fast it answers, and what it does now and next. With one team, the readers are the staff who use the software, the owner and the suppliers. Writing it shows the gaps.
4. **A record for each supplier.** Here are two from a web shop:

| With | Mode | What we use | Ends, or gets reviewed |
| --- | --- | --- | --- |
| Label supplier | Collaboration for three weeks, then X-as-a-Service | Shipping labels | The collaboration ends with the first release. Review when the supplier announces a change |
| Email provider | X-as-a-Service | Order messages | Review now. There is nobody to call |

### With several teams: plan

1. **List the flows of change:** the planned changes, the usual fixes, and who gets them. Write down which domains and which layers (screens, logic, data) each one touches.
2. **Draw the teams as they are,** and how work really moves. Mark every handoff. Put in each group that a team has to wait for, also one that only hands out accounts. Write down as undefined what fits no type.
3. **Get the wanted parts and interfaces from the architect,** with the reasons, such as a separate release or a rule that has to hold in one place.
4. **Draw the stream-aligned teams first.** Each one can change, test and release its part without waiting. Put the skills that the part needs inside the team. A database expert whom everybody waits for becomes an adviser, and stops being a gate.
5. **Check the load of each team.**
6. **Add another type only where a team carries too much,** and choose it by the cause. Deployment, monitoring and other work that every team repeats call for a platform. A missing skill calls for an enabling team. Rare expert knowledge calls for a complicated-subsystem team. A rule that every team has to meet, such as privacy, is better taught by an enabling team than checked at a gate. An approval that a law or a contract demands stays.
7. **Give each pair of teams that must work together a mode,** and each team an API. Agree which versions work together, and how the two sides are tested together.
8. **Count the teams that each change needs,** now and in every alternative.
9. **Write the decision down, and bring it to the owner.** The record has the wanted design, each team with its type and purpose, the interactions with their ends, the load check, the count, the accepted exceptions and the alternatives. It also says who decides, when it gets reviewed, and what would reverse it. Teams shape the system, so the record belongs with the design. Ask the architect to put it there.

Here is a count for a web shop. In the first design, a web, a services and a data team each own a layer, and operations makes every release. In the second one, an orders team also owns the order messages. A payments team owns payments. Both release by themselves on a platform.

| Planned change | Touches | Teams by layer | Teams by flow |
| --- | --- | --- | --- |
| Pickup in a store | Orders: screens, logic, data. Messages: logic | 4 | 1 |
| Gift cards | Orders: screens, logic. Payments: screens, logic, data | 4 | 2 |
| Fix the address form on phones | Orders: screens | 2 | 1 |

The count is a hint, and no measurement. Each team after the first means a handoff or an agreement. A platform service that is used as it is does not count. A change to the platform does. A team that makes every release counts for every change.

Give a part a team of its own only when its changes come often and on their own. When they mostly follow another team's changes, the two teams will keep waiting for each other. That is why messages stay with orders here.

### Get ready

- Give the ticket to the team that owns the part.
- When the change touches another team's part, send that team a proposal, or ask it for the operation that its interface lacks. Don't hand out a ticket that edits another team's part.
- When two teams have to find something out, start the collaboration first. Write down its purpose, its end date and the test for the end. Make sure that neither team has another one running.
- When a ticket uses a supplier or another team's service, check that the record names a contact.
- When a ticket brings a new domain, do the load check before the work starts.

### Look

- Which collaboration or facilitating has passed its end? Which team has two collaborations?
- Which parts were changed by a team that does not own them? Usually, an operation is missing from the interface. Fix the interface, and don't blame the team.
- Which changes waited for another team, needed an approval from outside, needed a shared test environment, or had to be released together with others? How many handoffs are there between finished code and release?
- Which teams talk although the design says that they need not? An interface, a service or a boundary does not fit.
- Do teams file tickets with the platform team for routine work, or build their own way around it?
- Can the people who check and decide still keep up?

A handful of changes measures nothing. It shows what to ask about.

### Replan

| Signal | What it may call for |
| --- | --- |
| A team says that it cannot keep up | Make a domain simpler, move one to another team, automate a manual step, take meetings and support questions off it, or add a platform service |
| A team grows past about nine people, or a group of teams past about fifty | Split by stream. Then bring the design in line with the new teams |
| Two teams talk more than planned | Fix the interface, the platform or the boundary |
| Collaboration or facilitating passes its end | Extend it with a written reason and a new date, turn it into a service, or stop |
| Handoffs, waits and shared releases go up | Look for a boundary that no longer matches the flow of changes |
| A planned change needs several teams | Think about moving the boundary before the change, and not after it |

Write a change to the teams as a proposed design change. The owner accepts it before the work goes on, and the architect puts it into the design. Say what the domains, the interactions and the team API are before and after. Add the reason, the options, the effects, who decides, from when it holds, and what would reopen it. Name the options in these terms: make a domain simpler, remove extraneous load, move a domain, split the team, do nothing. The proof is the team's own answer, some weeks after the change.

Prefer small and frequent changes to one big reorganization.

### Close

- End a collaboration with what the teams learned, decided or made, such as a written contract. After that, one team uses the other one's service, or they stop working together.
- Judge a service by how much it is used, and how satisfied its users are. Judge facilitating by how soon the helped team works alone.
- Go through the whole team design again on its review date. It is a snapshot.

## What changes for the other roles

- **Owner.** Decides about the teams, and accepts each exception.
- **Architect.** Takes part in every decision about teams, because it shapes the system. Names the wanted parts and interfaces first. With one team, keeps the boundaries inside the application by design, because nothing in the organization holds them.
- **Developer.** Changes only the parts that the team owns. Proposes a change to another team's part, or asks for the missing operation. Writes down how a part is changed and run, so that nobody is the only one who knows it.
- **Design engineer.** Keeps on record which team owns each part. Reports parts that were changed by a team that does not own them, and interfaces with nobody on the other side.

## Watch for

| What you see | What is wrong | Then |
| --- | --- | --- |
| The boundaries in the design match no team | The design was made without the teams | Change the design or the teams. Ignoring it does not work |
| Operations is now called "platform", and still deploys for others on request | A new name for the old work | Turn each job into a service that teams use by themselves. Until then, write the team down as undefined |
| There is a team for each small component, and most changes need several | Such teams are only for rare expert knowledge | Put the parts of one flow into one team |
| Teams avoid the platform, or wrap it | It was built for its builders | Treat the teams as customers. Start from the load that they want to lose |
| A "collaboration" has no end, or nobody can explain a standing meeting | It hides that the two teams depend on each other | Set an end and a test for it, or change the interface |
| An enabling team works on one topic with one team for months, and its name is on that team's commits | It does the work, and teaches nobody | Set the date on which the team works alone |
| Requests from other teams fill the backlog of a stream-aligned team | It serves others directly | Move the service to a platform, or record the exception |
| Two teams repair failures together, each with its own tools | Tools shape the talking as well | Share the tools where teams must work together |
| People argue about which type a team "really" is | The model is a help, and no full description | Ask where the flow of changes is blocked |
| Only one person, or one conversation, knows a part | The part has no real owner | Write it down, and let another worker take the next change |

## Done when

- Every part has one owning team, and hangs on no single person or agent.
- Every team is one of the four types, or is honestly written down as undefined.
- The people on each team say that they can hold what they own.
- Every interaction has a mode. Collaboration and facilitating have an end.
- Every interface to another group has a channel, or a test against what is published.
- The owner has accepted the design, with its exceptions, its alternatives and what would reverse it.

## Then open

- `cache/teams/cross_team_coordination.md`: for the crossings that are left between teams.
- `cache/teams/which_one_fits_coordinating_teams.md`: when teams on one product still have to plan together.
- `cache/domain/domain_driven.md`: when a team owns a context of the business, for what that changes in the tickets. The architect finds those boundaries.
- `cache/deployment/which_one_fits_modular_monolith_or_microservices.md`: when a team boundary may also become a separate deployment. The architect offers that choice.
- `cache/contracts/which_one_fits_interfaces_across_teams.md`: for the contract that ends a collaboration. The architect offers that choice.
- `cache/practices/ci_cd.md`: when the teams cannot release on their own yet.
- `cache/agile/which_one_fits_small_team_delivery.md`: for how one team runs its own work.
