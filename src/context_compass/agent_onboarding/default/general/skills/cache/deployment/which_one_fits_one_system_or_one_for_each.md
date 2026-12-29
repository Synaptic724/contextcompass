# Which one fits: one system for all customers, or one for each?

Purpose
- Help the architect and the owner decide whether a second customer, branch or country joins the system that's there, or gets an installation of its own.

Use it when
- Software that was built for one is going to serve more: a second branch, twenty customers, another country.
- A big customer wants their own database, their own release day, or something that nobody else gets.
- Somebody asks for "multi-tenant" (many customers in one system), or wants a copy for each place "because their things are separate anyway".
- Every customer has an installation already, and keeping them alike takes more and more time.

**You don't need it yet** when the second one is only an idea. Write down which decisions rest on there being one customer, and build for one.

**How to keep customers apart inside one system is a page of its own:** `cache/access/many_customers_in_one_system.md`, also for one program with a database for each customer. Bringing separate installations together isn't covered. This page helps you choose. It doesn't show that sharing is safe. If customers who mustn't see each other's data would share a system, tell the owner that. Somebody qualified has to show how they're kept apart, before the second one's data goes in (`subjects/security.md`).

"Customer" stands here for anybody who could get a system of their own: a company, a branch or a country.

## The options
- **One system for all.** The plain way: one installation, one database, and every record says whose it is. A branch is data, and not a server. What differs is a setting. This is enough when they belong to one business, and only values differ.
- **One system, and a part of its own for the one that's different.** That part has its own words and rules. It shares with the rest only what both sides have agreed on.
- **One for each.** Every customer has an installation and a database of their own, and none of them knows about the others. All of them come from the same code, each with its own settings.

## Ask first

**1. Which rule has to hold across all of them?** Go through the rules in the design entries. Could two customers break one of them together, while each is right on its own?

| Answer | It points to |
| --- | --- |
| Yes. Two branches of a tool rental share a van, and it can't be out twice at once | One system. Whatever decides this has to see both branches. With one for each, every installation checks its own list. Both lists are right, and the van is booked twice |
| No. Nothing that one of them uses belongs to another | Either one. The next questions decide |

**2. Do their words differ, or only their values?**

| Answer | It points to |
| --- | --- |
| Values, or a few rules: opening hours, a deposit, the longest rental | One system. Give each thing that varies a name, and choose it by customer in one place. It goes wrong when "if it's the big customer" turns up all over the code |
| Words too. A country's law has things that exist nowhere else, other experts own them, and they change at their own pace | A part of its own. That alone is no reason for a second installation |
| One of them wants to ship their own code | Another question: `cache/extension/which_one_fits_plugins_or_configuration.md` |

**3. What does each of them need for themselves?** Ask who set it, and what has to be true in the end.

| They want | Ask | It points to |
| --- | --- | --- |
| Their own database | What has to be kept apart: a login, a store, a network, a service or an audit? | Its own login and one way in can be enough inside one system, if whoever set the requirement agrees. If it has to be a store or a network, one for each |
| Their own release day | Do they want something to open later, or do they decide whether a version comes in at all? | To open later: one system. Install it for all, and open it for each on their day. They decide: one for each, and old versions stay in use |
| Their own country | Which text asks for it? (`cache/risk/outside_rules.md`) | Without a text, nothing yet. With one, "one database in one place" is open again |
| Not to go down with the others | What can they do by hand, and for how long? | If all of them can get through a few hours, one system. If one has to go on while the rest is down or cut off, one for each |

**4. Who installs, watches and restores each one?** If nobody can, stay with one system.

- **If question 1 says "one system" and question 3 says "one for each",** no option gives both. Installations that ask each other make the rule depend on the connection between them. Show the owner what each choice loses. They say which need gives way.
- **If nothing decides,** compare two costs: running one for each, times the number that you expect, and keeping them apart inside one. The second is in `cache/access/many_customers_in_one_system.md`, under "What it costs".

## Where each one works best
- **One system for all:** branches of one business that share people, vehicles or stock. Not when one of them has to go on while the rest is down, or decides about its own versions.
- **A part of its own:** a country or a line of business where other experts own the words. Not when only values differ. A few stable differences need nothing more than a table of settings.
- **One for each:** companies that share nothing, and that each need their own release day or place, or mustn't go down together. Not when "their things are separate" is true of the tools, and not of the van.

## What each one costs

| | One system for all | A part of its own | One for each |
| --- | --- | --- | --- |
| A rule that spans them | One place keeps it | One place keeps it, in the shared part | No installation can keep it alone |
| Hosting and releases | As today, while one database can carry all of them | The same | Once for each, so two are roughly double. Each has its own yes, its own look after a release, its own alarm, and a backup that somebody has put back |
| Who may see what | One set of roles, and one record of who looked | The same | One set for each, and somebody keeps them alike |
| A breakdown | Stops everybody | Stops everybody | Stops one |
| One more difference | Each combination is one more case to get right and to test | It stays out of the others' way. What the two sides agreed on has to be kept up | A setting, or a version that only one customer has |
| Work before the second one comes | The most: the list below | The list below, and the agreement between the two sides | The least. It comes back with every release |

**Before a second one joins your system,** go through the HLD and the design entries for everything that was only true with one. Ask a developer where the code takes it for granted. An entry that says nothing about it may need a change too, because nobody had to ask until now.

| With one customer | Ask now | When nobody asked |
| --- | --- | --- |
| A name meant one thing | Is it one thing everywhere, or one at each place? The van keeps one number everywhere. "Drill 3" needs its branch in its name, wherever somebody picks or sees it | The van has two numbers, and goes out twice. Or a free Drill 3 is refused, because the other branch's Drill 3 is out |
| A rule looked at one place | Does it hold across all of them now? Which new rule comes with the distance? | The van is due back at four in one branch, and goes out at four from the other, an hour's drive away |
| The staff could see everything | Who may see the others' records? The owner decides | One branch reads who rents from the other |
| One address, one set of hours, one clock | Does every message, list and page say which branch it means? Do all of them share a time zone? | Somebody drives to the wrong branch |
| Decisions rested on one customer, or on today's numbers | Which ones? Each of them is open again. Can one database carry them all? | A reason that's gone still decides |
| A breakdown stopped one business | May all of them stop at once? | One bad release, and everybody stands still |

**Look for this order in the plan.** First, every record that's there is marked as the first one's. Then every way of writing checks the wider rule, also the nightly job and an older version that's still running. The second one opens last (`team_onboarding/default/software_development/playbooks/managing_the_environment.md`), and only when these results are there:
- Two people in different branches book the van for the same hour, at the same moment. One of them gets it.
- Each branch rents out its own Drill 3 for the same hour. Both can.
- A message from each branch shows that branch's address.

The first booking at the second one ends the simple way back. To go back to one after that, stop new bookings at the second, keep the wider rule, and settle first what's already booked.

## What combines, and what clashes
- **Settings** go with one system, and with one for each. Say who may change a value, and what happens to the records from before. A setting that has grown its own rules, expressions or rights isn't a setting any more.
- **Plug-ins** go with one system, when others ship their own code on their own schedule. None of them may loosen a rule that spans all customers.
- **One for each goes with one code for all.** Once a customer gets code that only they have, somebody has to check and release that version by itself, every time.
- **One for each clashes with a rule that spans them.** More care inside each installation doesn't help. Each one is already right about its own list.

## What would change the answer
- **Toward one for each:** a branch has to go on while it's cut off from the rest. A customer comes from another region. Somebody outside decides about their versions.
- **Toward one system:** something turns up that two of them share, such as a person, a vehicle or a stock.
- **Toward a part of its own:** somebody says "that isn't what we call a rental", and a setting can't express the difference.
- Write it beside the decision, such as: "Holds while one place decides every booking of the van. Look again when a branch has to book without a connection."

## Then open
- `cache/deployment/modular_monolith.md` for one system whose parts keep their own data
- `cache/domain/domain_driven.md` for a part with words of its own
- `subjects/running_it.md` for what it takes to run each of them
- `cache/extension/which_one_fits_plugins_or_configuration.md` when they want behavior of their own
- `cache/data/schema_evolution.md` to give the records that are there a customer
- `cache/data/copies_that_meet_again.md` when a branch has to go on while it's cut off
- `cache/access/many_customers_in_one_system.md` for what keeps them apart, once they share a system
- `cache/access/roles_and_rights.md` for who may see what inside it
- `subjects/security.md` for who has to check it
- `cache/risk/outside_rules.md` when a law or a contract asks for it
- `subjects/record_a_decision.md` to write the answer down
