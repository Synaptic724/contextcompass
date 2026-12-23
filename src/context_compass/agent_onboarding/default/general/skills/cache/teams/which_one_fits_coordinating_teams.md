# Which one fits: How should several teams coordinate software delivery?

Purpose
- Choose the lightest arrangement that gets a change tested as a whole and delivered in time, when it needs more than one team.

Use it when
- A change failed or waited, although every team said that its own part was done.
- Teams find out too late that they need something from each other.
- The owner asks for Nexus, LeSS or SAFe, or asks whether one of them is needed.
- Shared events or plans exist, and nobody can say what they still bring.

The options
- **Direct dependency management** (the plain way). Every crossing between teams gets a named counterpart on each side, a condition that both understand, and a joined test: a run of the real parts together. All other work stays with the team that owns it.
- **Nexus.** Scrum for about three to nine Scrum Teams on one product. It adds shared planning and inspection. A Nexus Integration Team is accountable for a Done Integrated Increment every Sprint: the combined product, working, and up to the Definition of Done, the shared quality bar.
- **LeSS (Large-Scale Scrum).** Two to eight feature teams on one broad product, with one Product Backlog and one common Sprint. A feature team can finish a whole change for a user, through all the technical parts. The teams coordinate directly. LeSS Huge is the form for more teams.
- **SAFe at train level.** An Agile Release Train is a long-lived group of teams, often 50 to 125 people. It serves one value stream, the continuing work for one set of users or customers. It plans objectives, capacity and dependencies together, for several iterations at a time.

First see whether one team can do the whole change, or whether another owner or another interface removes the crossing. If so, none of these is needed. Several agents that work for one owner are one team too. What limits them is the time to check their work.

Ask first

When the owner or a contract has fixed one of these, run that one, and say once if it fits badly. Don't look for it in the config: `dev_cycle` only names the cycle that a team runs. Nexus and LeSS build on Scrum, so offer them only when it allows Scrum. When nothing is fixed, start with one recent change that failed or waited. Find the first thing that was missing. Then ask which arrangement could have dealt with it in time.

| Ask | If the answer is | It points to |
| --- | --- | --- |
| 1. What must these teams deliver together, and where did the last result break or wait? | One interface, between teams that otherwise work alone | Direct dependency management |
| | One product that keeps breaking or waiting where the teams' work meets | Questions 2, 3 and 4 |
| | Related solutions that keep needing the same supplier, platform or rollout window | Question 5 |
| 2. Did the teams try to refine the work together early, and run a joined test with the real parts? | No, or only with stand-ins | Try that first. It is the plain way |
| | Yes, and dependencies still surprise several Scrum Teams every Sprint | Nexus. Look for the cause in the structure at the same time |
| 3. Can one team take an ordinary change from the user's need to a working feature? | No. Most changes queue at a team for each layer, and the managers are ready to change who works on what | LeSS, if the teams share one product |
| | Yes, or the only wait is for a real outside supplier | Direct dependency management, or Nexus when question 2 points there. The number of people alone is no reason to restructure |
| 4. Can one Product Owner order the whole product and learn directly from its users? | Yes | Nexus or Basic LeSS. Weigh the need for somebody accountable for integration against the cost of changing the teams |
| | It is one product, too broad for one person, and its customer needs form lasting groups | LeSS Huge, if one overall order and one combined result still hold |
| | No. Several streams compete for money and specialists | Find one coherent value stream before anybody plans a train |
| 5. Who can commit the supplier, the specialist or the test environment? | The team and the provider can book a slot together | Direct dependency management |
| | Several teams compete for the same people or windows, and a change of priorities needs a common decision | A train, if the people who make that decision take part. A forecast alone reserves nothing |
| 6. What happens when a handoff is missed, and who sees it? | A small delay that can be undone, and both teams see it | Direct dependency management, with a clear point to stop |
| | Private data, a service that people rely on, or several sites are hit before anybody sees it | First a stronger test of the whole path, and a person who may stop it. Pay for standing coordination only if it brings such decisions forward on many changes |
| 7. Do the parts have to wait for the release date before they are tested together? | No. Only the release waits for an approval | Test together now, in every arrangement. Leave the approval at the release |
| | One hard cutover date cannot be avoided | One shared plan with the versions, the people, the approval, the joined test and the way back. Unaffected work goes on |

Where each one works best

What the teams share matters more than how many people there are. A big organization with independent services may need a few agreements and nothing else. A small product that several teams change all the time may need a regular joint check.

- **Direct dependency management**
  - Works when crossings are few, or when teams release on their own behind stable contracts. Both sides can act, and can get the right counterpart into a test.
  - Stops working when similar changes on one product still fail after a shared contract and a timely joined test. Other signs: a few people broker every change, or each pair has a sensible plan and nobody sees the whole before the release.
  - Looks like: a parcel app needs one new field from the company that prints its labels.
- **Nexus**
  - Works when several Scrum Teams that already work well build one product, and the trouble is to see and fix integration in time. It needs one Product Owner with real authority, and people who can improve the combined tests.
  - Doesn't work when Scrum itself doesn't work yet, when the products are unrelated, or when one team could own the whole change. It also fails when teams queue for the integration team to merge and test for them.
  - Looks like: three Scrum Teams build one parcel app, and tracking breaks whenever their changes meet.
- **LeSS**
  - Works when ordinary changes queue at layer or specialist teams, and the organization will really change that. Teams get the skills, the access to all the code and direct contact with users.
  - Doesn't work when component teams only get a new name. It costs more than it brings when teams already own useful slices and only miss a timely joint check. It is impractical when the teams cannot sit together, or cannot reach customers and product decisions.
  - Looks like: every new delivery option waits in turn for the screen team, the routing team and the data team.
- **SAFe at train level**
  - Works when objectives keep competing for the same teams, suppliers or windows, and the people who decide about capacity, money and governance plan and inspect together.
  - Doesn't work when the teams seldom need each other, or when the problem is one missed supplier session. A full plan also helps little while the supplier has not committed.
  - Looks like: tracking, customs and partner depots compete all year for the same supplier test window.

What each one costs

| | Direct | Nexus | LeSS | SAFe train |
| --- | --- | --- | --- | --- |
| Standing effort | Low. It gets expensive when the same issue comes back, with unplanned calls and waits for specialists | Shared events every Sprint, and people who look after integration | New ownership, cross-training and shared tests before it pays off. Later, less handing over | Roles, events and preparation take a lot of time. They pay when the trade-offs matter and the people present can make them |
| Time to deliver | Fast when the counterpart is free. Waits when nobody booked the shared slot | The first joined test comes earlier than in a final assembly | Fewer handoffs for each change, once the teams have the skills | Books a scarce window before schedules collide. Small fixes get slow if they wait for the next event |
| Testing the whole | Somebody has to arrange each test, and write down which versions ran | Failures show every Sprint. Weak when integration waits for the end of the Sprint | A team tests its whole feature. It needs shared environments and time to learn | A System Demo every iteration. The real supplier, the rollout and the way back need tests of their own |
| Upkeep | A few live agreements. Promises made in passing hide dependencies | Contracts that drift get noticed. A permanent integration queue keeps the teams tied | Related parts change in one pass. Broad access to the code needs common design rules, tests and mentors | Interfaces and owners become explicit. Overlapping plans need upkeep |
| Growing | A few people cannot broker a dense set of shared decisions | More shared changes make the shared test and the ordering more expensive | No extra queue for each layer. Requirement Areas can carry more teams | Shows who competes for what. Independent work inside the train only makes the plan bigger |
| Private data | A small authorized pair can test it. Each side may think that the other one has the safeguard | The quality bar can ask every team for proof. Broad reviews need made-up data | One team can check access and logs along the whole path | More people see more. Limit what is shared, and give every safeguard a clear scope |
| When it fails in use | A named owner can contain it. Fragile when one absent person holds the test history | The teams know which combined version was checked | A team can follow the failure through all the code | The way back can be planned for each team and each group of users. A green status for the whole train says nothing about one site or one waiting item |

None of the four makes the software faster, or gives a supplier more capacity.

What combines, and what clashes
- Direct contact, compatible contracts and early joined tests belong inside all four.
- Continuous integration and a limit on unfinished work fit with all four. The first makes the shared quality bar checkable. The second stops work from piling up at a review or an outside test.
- A late approval goes well with frequent integration. It clashes when teams wait for the approval before they combine their work, because failures then surface later.
- When the wait follows the team boundary, change the boundary. A shared event only shows the wait.
- Nexus and LeSS cover the same scope: one product, one Product Owner, one Product Backlog, one Definition of Done. Both can use feature teams. Nexus makes somebody accountable for integration. LeSS leaves the daily coordination to the teams. Match the framework to the scope, and don't stack the roles of two on the same work.
- Basic LeSS clashes with a backlog for each component, and with Sprints that start at different times.
- Nexus clashes with a separate review for each team. One review inspects the whole.
- LeSS and Team Topologies give opposite orders for a queue at one team. In LeSS, every feature team may change all the code. In Team Topologies, only the owning team changes its part. LeSS fits one product under one Product Owner. Team Topologies fits streams that can each release alone.
- Two people who both set the priorities of one product clash in every arrangement. So does a planning event that local fixes have to wait for.

What would change the answer
- **It is a tie.** A pair that finds the crossing early, confirms the shared slot in time and runs the same joined test has the same proof as Nexus. Keep the pair. Nexus earns its cost when separate plans keep finding the crossing after the slot is gone. When the supplier cannot deliver in time, both wait.
- **From direct to Nexus:** similar changes on one product still fail where they meet, after joint refinement, contracts and early tests.
- **From direct or Nexus to LeSS:** a joined test shows that the real problem is who may change what, and who may talk to users. The organization also has to be able to enable feature teams. Keep the joint checks while the teams learn.
- **From Basic LeSS to LeSS Huge:** one Product Owner keeps losing sight of related customer needs, and lasting groups of needs can each keep whole feature teams busy. If the split would follow technical layers, fix those boundaries first.
- **Toward a train:** product and supplier decisions collide again and again, and neither one Sprint nor one counterpart can settle them.
- **Away from one product:** it turns out to be several, each with its own customers. Draw the product boundaries, and manage the few crossings directly.
- **Back to something lighter:** contracts and ownership have settled, teams integrate as a routine, and ordinary changes no longer wait for a central event. Keep the contract tests and the direct contact.
- **No reason by itself:** more people, a second site, or more output from agents.
- **To see whether a change helped,** take the same set of changes, with the ones that still wait at the cutoff. Look at the time to the first joined test, the wait for suppliers and decisions, the time spent coordinating, and the faults that reached users. Note what else changed.

Then open
- Any of the four: `cache/teams/cross_team_coordination.md`. It has the rules of each one, and how the project manager runs it.
- Nexus or LeSS: `cache/agile/scrum.md` first. Both build on it.
- The wait follows the team boundary: `cache/teams/team_topologies.md`.
- Two teams need an agreement about an interface: `cache/contracts/which_one_fits_interfaces_across_teams.md`. The architect offers that choice.
- The whole is tested early, and only the release waits: `cache/practices/which_one_fits_release_frequency_and_control.md`.
- It is one owner with several agents: `cache/agile/which_one_fits_one_person_and_several_agents.md`.
- The open question is who chases the handoffs: `cache/managing/which_one_fits_project_coordination.md`.
