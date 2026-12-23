# A place to try it: planning version

Purpose
- Have the test places that this project needs, and no more: each with a purpose, somebody who uses it, and a day on which it goes.

Use it when
- A release is coming, and there is nowhere to try it except the live system
- The owner asks: "Can I see it before the customers do?"
- Nobody knows who uses the third test system, or who pays for it

Don't use it when
- Nobody depends on the software yet, and it can't reach people or money. The developer's own computer is enough.

Ask first
- The owner: "Who has to see it before the customers do?" Somebody outside the team needs a place that stays, with an address and a sign-in.
- The owner: "May customers' records go into it?" The plain answer is no. A yes costs more: the place has to be protected like the live one. What the law asks for isn't covered here.
- The developer: "What can't it show?" The owner hears that before the yes to a release.

Which ones, and what they cost

| When | Place | Cost |
| --- | --- | --- |
| From the first day | The developer's own computer, with made-up data | Nothing each month |
| Changes get in each other's way, or somebody wants to look at one | One for each change | Each one costs while it runs |
| Before the first customers | One that stays, built like the live one. The release loop installs there, takes it back there, and lets somebody try it there | A second system, every month |

- The sum is the hours that it runs, times the price for an hour, plus storage. The prices stand on the provider's page. A place that runs 50 of the 168 hours in a week costs 30% of the hours. Storage goes on.
- A smaller copy is cheaper, and says nothing about speed.

The rules that make it what it is
1. **A place that can write to real people, or move real money, counts as live.** Everything in it then takes the owner's yes.
2. **One trial at a time in the place that stays.** The ticket says who has it. Two at once spoil each other's result.
3. **Every place has an end.** Nobody repairs a forgotten one, and it still costs.

How to run it with this team
- **Plan.** The place that stays is a piece of its own, before the first release. It's done when a made-up order went through to the end, and nothing left the place.
- **Look.** Once a month, with the service ticket: which places run, who uses each one, what it costs, and when it goes.
- **Close.** When a change or a plan ends, its place goes too, with its data, its keys and its address.

What changes for the other roles
- Developer: builds each place, and says what it can't show.
- Design engineer: "Running It" in `src_architecture.md` says how to start each one, and how to tell it from the live one.

Done when
- Each place has a purpose, a user, a monthly cost that the owner has agreed to, and an end.

Then open
- `subjects/what_it_costs.md`: the cost goes under "Every month".
- `working/let_somebody_try_it.md`: when somebody is about to try it there.
- `cache/running/open_for_the_first_time.md`: for what else has to be there before the first customer.
