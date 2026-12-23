# Security incident: planning version

Purpose
- Get a break-in handled so that the owner decides in time, the traces stay, and nothing that helps somebody to get in goes public.

Use it when
- Somebody has seen, changed or taken something that they shouldn't have, or somebody says so
- An account is in use that should be closed
- A supplier reports a weakness in something that is live
- Somebody asks "Can we switch it on again?" after such a case

Don't use it when
- Somebody can't get in any more because their right has ended. Then the rule works
- The right people can't get in, and nobody has seen anything of somebody else's. That's an ordinary incident: `subjects/when_it_breaks.md`

Ask first
- What did somebody see themselves, when, and on which page? What is only suspected?
- Is the way in still open?
- Whose data is behind it, and what kind?
- What may the team close without asking (`special_instructions/live_system.md`)?
- Can strangers read the repository?

The rules that make it what it is
- **Keep what somebody saw apart from what is suspected.**
- **Don't ask anybody to show it again.** Whoever reported it gives the time, the page and what they saw.
- **Nobody cleans up before the traces are saved.**
- **A missing log is a gap, and not a "no".** When somebody says "nothing was taken", ask which hours the log covers.
- **Working again and knowing what was taken are two answers. They close separately.**
- **The record is private from the first minute.** That isn't to hide it. The owner decides who has to hear about it.
- **What the law asks for after a leak isn't covered here.** Tell the owner that at once, because there can be deadlines.

What goes where

| | On the ticket, when strangers can read it | In the private folder |
| --- | --- | --- |
| What happened | "There is an incident. The invoice page is closed." | What somebody saw, when, and what is only suspected |
| How it works | Nothing | The way in, the versions that have it, and since when |
| Who | Which agent has it | Who reported it, whose data it was, who was told |
| Traces | Nothing | Where the originals are, which hours they cover, what is missing |
| What comes next | When somebody looks again | The next decision, who makes it, and by when. This stands at the top |
| The end | "The invoice page is open again." | What was taken as far as anybody knows, what stays unknown, and who decided what |

- **About the case itself, a public ticket says only what a user can see anyway.** When nothing visible is closed, one sentence is enough: "There is an incident."
- **Never in either one:** passwords, keys, session codes, links that let somebody in, and screenshots of people's data. Write down where the original is.
- **Everything in a public repository is as public as the ticket:** comments, commits, branch names, and the known faults in "Running It". A pushed repair shows the hole, too. Ask the owner when it goes out.
- **This holds until nobody can use the fault any more,** and the owner agrees.
- In a private repository, the ticket still gets only a pointer. More agents read it than need to know.

Who hears what

| Who | What |
| --- | --- |
| The owner | Everything, at once, with the decisions that are theirs: whom to tell, what to close, when to open |
| The developer who closes it | The way in, the time, and what they may do |
| The other agents | That this part is closed, and that nobody changes it. Not why |
| People who use the software | What doesn't work, what they can do meanwhile, and when they hear more. Nothing about how. You write it, the owner agrees and sends it |
| People whose data it was | What the owner decides |
| Whoever reported it | That somebody is on it, and how it ended |
| The supplier | The error and a reference number, and no customer's details |

How to run it with this team
1. **Start:** the private record first, then one sentence on the ticket. One developer acts. Say when somebody looks next. When no session is open then, it's a person.
2. **Two lists:** what has to be true before it opens again, and what nobody knows yet about what was taken.
3. **Look:** what is new, which list does it belong to, and which decision does it change? A later fact can bring in another version, or an earlier hour.
4. **Open again:** the developer shows that the right person gets in, that the wrong one is refused, and that the data is right. The owner says yes, and names what opens and where.
5. **Hand over:** the next agent reads the private record. It says what is closed, what must not be done again, and what is still owed. They write that they have taken it.
6. **Close in two parts:** "it works again" on the ticket. "What was taken" goes on in the private folder, with somebody who has it, and a date.

What changes for the other roles
- **Architect:** comes in when the owner agrees. Did the design say when a right ends, what gets logged, and how this part can be closed alone?
- **Design engineer:** leaves it out of the context docs for as long as somebody could use it.

Watch for
- **A stranger who asks for details on the ticket.** It's only information, and gets no answer about how it works.
- **A backup as the quick way out.** It brings back rights that were taken away, and it can wipe the traces.
- **Opening it for everybody** to get people working. That turns an outage into a leak.
- **"We looked twice."** Two agents that read the same incomplete log are one witness.

Done when
- **It works again:** both sides were checked, the owner said yes, and people know it.
- **What was taken:** the owner has seen what is known and what stays unknown, and has decided whom to tell.
- Every question that is still open has somebody who took it, a date, and what would close the page again.
- Nothing public shows how it worked.

Then open
- `subjects/tell_people.md`: for the words
- `cache/incidents/repair_wrong_data.md`: somebody changed data
- `cache/incidents/problem_management.md`: for what made it possible
- `cache/practices/secure_development.md`: the repair has to be planned and proven
- `cache/promises/suppliers.md`: the fault was a supplier's
- `cache/running/requests.md`: nobody closes the accounts of people who leave
- `cache/access/keys_and_secrets.md`: a key has leaked, and somebody has to change it
