# Look after a live service: planning version

Purpose
- Set up the service ticket with the owner, look in a way that changes something, and notice when nobody looks any more.

Use it when
- People use what the team has built, and the tickets of the plan are closed
- The service ticket has to be set up, or its last entry is old
- The monthly page is due
- Somebody asks "Do we need ITIL for this?", or any process at all

Don't use it when
- Only the people who build it use it, and it can't reach real people or real money. Then one line is enough: who looks, and what runs out by itself.
- Something does harm now. That's `team/incident_loop.md`.

Ask first
Fill in the ticket from the design and from "Running It" (`src_architecture.md`). Then ask the owner what is missing, one question at a time:
1. **Who answers for it, from end to end (the service owner)?** One person. When two people name somebody different, or say "the team", it's nobody. Next to it: who signs and ends the contracts, who can reach each supplier, and who may accept that a promise isn't kept. One person can be all of these.
2. **What do people get, and what isn't part of it?** From the outside in, and in their words: "Order by two, and it leaves today."
3. **Which one or two results matter most to them, and how would we see that they came?** A number without any experience behind it is a guess. Say so, and set a day on which you look at it again.
4. **When do people need it, and when does somebody answer?** When the design doesn't say it, that's a question for the architect.
5. **What do we get from each supplier?** "Labels: they promise that their system is up 99.5 percent of the time. They help on weekdays from nine to five, and we last tried that on March 3. The contract ends on June 30. Without them, we write 30 labels a day by hand." Put their hours next to yours. Every hour in which people need it and the supplier doesn't answer is yours.
6. **What is still owed from before?** Old orders, old versions, and gaps that the owner has accepted.

The rules that make it what it is
- **One person answers for the whole result,** also for what a supplier gets wrong. An agent can't be that person.
- **A promise changes forward, from a date.** Nobody lowers it after a miss to make the miss go away. When a fact comes in late, correct the month, and write down the day and the reason.
- **A supplier's failure counts as a miss.** People didn't get it, whoever's fault it was. The page names the cause.
- **What must never happen isn't part of a percentage.** It has a line of its own.
- **Silence isn't health.** When nothing came in, or a number stands still, it's unknown until somebody has sent a case through.
- **Every action has one owner, and an end that anybody can see.** "Done" comes with what shows it.

How to run it with this team
- **Set it up** with the first release, or as the first thing when people already use the software that you take over. The form is `project-manager-service.md`. Names, phone numbers and accounts go in the private folder, and the ticket gives the role, such as "the owner". What may be done without asking goes in `special_instructions/live_system.md`.
- **A good look** asks the same questions each time, in this order:
  1. Did what we decided last time happen?
  2. Did the result reach people? Look at the result, and not at the parts.
  3. What came in, and what keeps coming back? Several reports can be one failure, and each person still gets an answer.
  4. What falls due before the next look?
  5. Is every line on the ticket still true?

  It ends with a decision: change something, watch it, or leave it alone. Reading the numbers isn't a look.
- **The monthly page** is one page for the owner, in the same shape every month:

| Line | What it says |
| --- | --- |
| Promised, and came | "640 parcels were due. 631 came on time, 6 didn't, and 3 we don't know yet. We promised 98 of 100." Count from what was due, and say what each number counts |
| Why not | Every cause, with its number. The supplier's number stands next to ours: "Their system was up 99.9 percent of the time. 4 of the 6 got lost there" |
| Never | What must never happen, and whether it did |
| What people said | Complaints, and what they keep asking. When the numbers are good and the complaints grow, doubt the numbers first |
| What it cost | This month's bills, and the contracts that renew soon |
| The owner's decision | What you recommend, and by when you need the answer |
| The next page | Its day. When it doesn't come, nobody is looking any more |

- **It has gone stale** when the software, a supplier or the need has changed and the ticket hasn't, or when complaints show that a number measures the wrong thing. Time alone does it too: people move on, and contracts renew. These show it:
  - Nobody can say at once who answers, what came last month, or what the most important supplier promises.
  - Asked about a supplier's last failure, people know when the supplier was back, and not when the customers were served again.
  - The way to reach a supplier has no day on which somebody tried it.
  - A supplier's notices go to one person's inbox.
  - A promise got smaller in the month after a miss.

  The best test: give a fresh agent only the ticket, "Running It" and one made-up case. It says what it would do, from the first report to a customer who is served, and changes nothing. Where it has to ask you, a line is missing.
- **Keep it small.** Enough is: one name, one place to turn to that somebody reads every day, one check of the main path from outside, one check of the result that people care about most, a list of the suppliers with a way to reach help, and one safeguard that somebody tries each year. With less than that, nobody really looks after it. When something was missed, add to that place, and nowhere else.
- **When somebody wants a method,** ask which decision keeps going wrong:

| What keeps going wrong | What helps |
| --- | --- |
| Nothing so far | No method. The service ticket is enough |
| New versions go out while people can't finish their task | SRE (site reliability engineering): a goal that is measured, and a rule that holds back risky versions once it's missed. It works only when the owner backs that rule |
| Reports wander between support, suppliers and developers | A few practices from ITIL 4: who has to take it, by when, and who tells the customer |
| Several companies have to work the same way, or a customer wants proof | FitSM, for a scope that you name. Read first what exactly they ask for, and claim only what you really do |
| Bringing many suppliers together is a full-time job | SIAM (service integration): somebody who does only that |
| A supplier is slow, and every handover works | No method. Find a way around that supplier |

- **When you close it,** after a year or with a new main version, ask the owner what they decided because of the page. Drop what nobody reads. Take over what is still owed, and every gap that was accepted.

What changes for the other roles
- **Architect:** decides with the owner when a promise doesn't fit the hours or a supplier. The design changes first, and then the ticket.
- **Developer:** says at the end of each piece whether it brings a new alarm, a new kind of request, a supplier or a date. You put that on the ticket.
- **Design engineer:** corrects "Running It" whenever a supplier or a part comes or goes. During an incident, an old map sends people to the wrong place.

Watch for
- A supplier closes its ticket, and you take that for the end. Check whether customers are served again.
- Work by hand that grows with every new customer. Write down how often it comes, before it doubles.
- An agent that promises to keep an eye on it. When its session ends, nobody looks.

Done when
- Somebody who stands in can take a case to its end with the ticket and "Running It" alone.
- The owner knows on which day the page comes, and what to do when it doesn't.
- Every line that can run out has a date, and somebody who acts on it.

Then open
- `cache/running/which_one_fits_who_looks_after_it.md`: nobody can be named, or somebody else takes it over
- `cache/running/requests.md`: people keep asking for the same thing
- `cache/promises/service_levels.md` and `cache/promises/suppliers.md`: the numbers, and what a supplier owes you
- `cache/promises/which_one_fits_slas_and_slos.md` and `cache/promises/which_one_fits_certification.md`: a customer wants a number or a certificate
- `cache/incidents/problem_management.md`: the same failure comes back
- `subjects/tell_people.md` and `subjects/what_it_costs.md`: for the page
