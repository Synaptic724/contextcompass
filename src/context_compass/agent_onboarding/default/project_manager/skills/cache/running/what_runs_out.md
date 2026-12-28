# What runs out: planning version

Purpose
- Keep one list of everything that ends on a day of its own, with the day on which somebody has to start, and a second person who can do it too.

Use it when
- "Does anything of ours run out soon?" Nobody can say, or that list on the service ticket is a year old.
- A mail says that a domain, a membership, a trial or a version is going to end.
- The bank card gets replaced, or somebody leaves, and nobody knows what ends with it.
- The first real customers are coming, and a part of it still runs on a free plan.

Don't use it when
- It has run out, and people are hit: `team_onboarding/default/software_development/general/team/incident_loop.md`.
- It's a contract with a company: `cache/promises/suppliers.md`.
- It's meant to end: `cache/running/switch_off.md`.

Ask first
- The owner: "In whose name is the domain?" Whoever stands in the registration holds it, whoever pays for it or uses it. If that's an agency, or somebody who has left, begin there.
- The owner: "Which card pays for what? Which accounts belong to a person, and not to the company?"
- The owner: "Where do the warnings arrive, and who reads them besides you?"
- The developer: "What did you set up that has an end? What renews it, and who would hear that it didn't?"

The rules that make it what it is
1. **Write down the day on which somebody has to start,** and not only the last one. Count back from it: the work, the release, and time for a second try.
2. **"It renews by itself" needs a day too,** the one on which somebody last saw it. The card behind it ends, and timed jobs get switched off. Some warnings have stopped as well: Let's Encrypt has sent none about certificates since June 2025.
3. **Two people can do each one.** Where only one is allowed to, such as renewing Apple's membership, it also stands in that person's own calendar.
4. **No warning goes to an address that ends with the thing.** When the domain is gone, so is the mail about it.
5. **"It still works" proves nothing.** A domain can go on for weeks after its last day, and an old version for years.
6. **You keep the list. The owner pays, signs and holds the accounts.** You bring them each step ready to do.

How to run it with this team
- **Plan.** Each thing gets a line in "What is due" on the service ticket: what it is, what stops, the first and the last day, who does it, who else can, and when it was last seen to work. Names, accounts and cards go in the private folder.

| What | What stops when nobody does it | When to start |
| --- | --- | --- |
| Domain | Website, mail, and every sign-in that sends a code by mail. Once it's deleted, the holder has 30 days to buy it back. A few days later, anybody can have it. Endings of countries, such as .uk, have rules of their own. A domain can also be stopped early, when a question about the holder's address stays without an answer for 15 days | Two months before. After a change of the holder, it often can't move for 60 days |
| Certificate | Visitors get a warning, and often can't get past it | Now, if somebody puts it in by hand. New ones last 200 days at most, 100 from March 2027, and 47 from March 2029. So it has to renew itself |
| App in a store | New people don't find it. Those who have it can go on | Every year: Apple's membership, and what the stores ask of new versions |
| Version of a language, a database or a system | Nothing on that day. But nobody repairs its holes any more, and a host can charge extra, or move it up on a day of its own | It's a piece in the plan, with a release. The developer says how long it takes |
| Token or key | One connection, from one minute to the next | The developer says how to change it without a stop |
| Free plan or trial | Everything on it, and a few weeks later its data too | Before the first real customer |
| Bank card | Everything that it pays for. Some services hear of the new card by themselves, and nobody can say which | In the month before |
| Somebody who leaves | What stands in their name: domain, tokens, timed jobs, card | On the day on which they say so |

- **Get ready.** The developer fills the list from what really runs, and not from memory.
- **Look.** Once a month: what has to start in the next three months? Once a year: what isn't on the list?
- **Replan.** When a rule or a host moves a last day, move the first one as well. Tell the owner what it costs.
- **Close** a line when somebody has seen the new last day, and not when the bill is paid.

What changes for the other roles
- **Developer:** says at each handover what has an end, and builds the check that notices a failed renewal.
- **Architect:** says which versions the design rests on, and until when.

Watch for
- Two last days for one version. The maker has one, and the host another. The one for the copy that you run counts.
- A budget alarm or a standing yes. They can end too.

Done when
- Each line has a first day, somebody, a second one, and a day on which it was seen to work.
- The domain is in the right name, and two people read its warnings at an address outside of it.

Then open
- `subjects/look_after_a_live_service.md` for the ticket on which the list stands.
- `cache/running/requests.md` to end the access of somebody who leaves, and `cache/access/keys_and_secrets.md` for the keys that they know.
- `cache/running/a_bill_that_grows.md` when something costs more since its last day.
- `working/put_a_decision_to_the_owner.md` when it takes money or a name.
