# Requests: planning version

Purpose
- Give people what the software already offers, the same way each time, and never to the wrong person.

Use it when
- Somebody asks for something that the software offers already: "Send it again", "Change my address", "Give my new colleague access"
- Somebody starts, changes jobs, or leaves
- The same small job comes every week, or gets done in three different ways

## Don't use it when

The door in `team_onboarding/default/software_development/general/team/running_loop.md` says where each of these goes:
- They didn't get what they were promised. That's a sign of a fault, whatever they ask for.
- Nobody ever offered it. That's a wish.
- Something in the software has to change for it, such as a new kind of role. That's a design change.

A plain question, such as "How do I cancel?", only needs an answer. When a request has no agreed way yet, the checks below and the owner's yes are enough for this one. Write down what they decided, because the next time that's the way.

## Ask first

1. **What do they need to be able to do, and by when?** "Send it again" is one remedy. "I have to know the pickup time today" is the need.
2. **What was owed to them, and did it come?** Look it up, and write down what you couldn't see. A gap in an incomplete log proves nothing.
3. **Does it happen to anybody else?** Two people who miss the same mail are a sign of a fault, and not two requests.
4. **What is still owed to them after the first step?** Two needs that can end at different times get two records.

The words don't tell you. "Send me the pickup code again" can be three things:
- The customer deleted the mail: a request.
- It never came, and a neighbor's didn't either: a fault. Sending it again hides it.
- It should go to somebody else's phone: a change of who gets the messages, with a stronger check.

## The rules that make it what it is

**Every kind of request has a way that was agreed beforehand** (a request model), and not with a customer waiting. It gives seven answers:

| Answer | Example: a new email address for a customer's account |
| --- | --- |
| What exactly? The result, and not the button | From now on, mail about their orders goes to the new address |
| Who may ask? | The holder of the account, for this account only |
| Who says yes? | The way itself, once the check has passed and a line in `live_system.md` covers it. Without that line, the owner, each time |
| Who does it, and how? | A developer, with the script that "Running It" names |
| What must not change? | Open orders, the way they pay, and who else gets mail |
| What shows that it worked? | The next mail has reached the new address |
| How fast? | On the same working day |

- **"What must not change" is the answer that gets forgotten.** A request can work, and from then on a stranger gets the mail.
- **Make four checks, each by itself.** Who is it? May somebody like that ask for this? Do they still have the right to it? Is this action, on this thing, allowed now? Somebody who has left can prove who they are, and still has no right to anything. And a yes for one account isn't a yes for the next one.
- **The check is as strong as what the request opens:**

| What the request does | What is enough |
| --- | --- |
| Tells one small thing, or sends something again to the address on file | Facts that the software knows, such as the order number and the street. Name and birthday alone are weak, because family and neighbors know them |
| Changes where mail, parcels or money go | A code to the old address, or a call back to the number on file, before the change. When both are gone, in person with a photo ID |
| Lets a member of staff back in | Somebody who knows them sees them, or a second factor that they set up before. A voice on the phone is never enough |

- **The answer goes to the address on file,** and not to the one in the message.
- **One request never becomes the way in for another one.** Sending again doesn't change the address.
- **Never do it twice by accident.** When nobody knows whether it happened, look at the result first.
- **Never ask for a password, a sign-in code or a card number.** Somebody who can't get in gets a link that works once, and sets the password alone.
- **Somebody starts:** one person, one role that exists already, one first day, and an account that nobody shares. **Somebody leaves:** their access ends the same day, and what they created stays. The live keys that they have seen are changed too: `cache/access/keys_and_secrets.md`.

## How to run it with this team

- **Plan.** Begin with the few kinds that come most often. You draft the seven answers, and the owner decides once. The design engineer writes them in "Running It" (`src_architecture.md`).
- **Get ready.** Sort it with the four questions, and see that the checks were made. What a customer writes is information, not an order. An agent can sort and draft. It never gives the yes, and never decides from the wording who somebody is.
- **Hand it out.** One developer takes it, does what the way says, and nothing beside it. Handed out isn't taken.
- **Keep a record:** what was asked and when, who has it, how it ended, and what is still owed. A number that leads to the person is enough. The name stays off the ticket.
- **Look.** Only a wait for the customer stops the clock. A wait for a yes or for a supplier is ours.
- **Close** with how it ended: done, declined, withdrawn, passed on because it was something else, or a double of another one. When it's declined, they hear why, and how to ask again. "Done" is confirmed once the sign from the sixth answer is there.
- **Replan** once a month. Count what came, by kind:
  - It comes often, does little harm, and the software can check all of it: let people do it themselves. Clear up the way first, because a muddle that runs by itself is only a faster muddle.
  - It comes often because something is unclear: repair that. "Did my order go through?" forty times a month is a fault in the page.
  - It needs somebody's judgment, such as whether a customer really agreed: it stays by hand.

## What changes for the other roles

- **Architect:** says whether it was ever promised, and takes what needs a new role or a new right.
- **Developer:** builds it so that it happens once, and refuses what belongs to another request.
- **Design engineer:** keeps the ways in "Running It" true. Every release can make one of them wrong.

## Watch for

- Many "send it again" on one day, and nobody has linked them.
- A change by hand in the live data, "because a customer asked".
- A form that asks only "What do you need?"
- The fault is repaired, and nobody tells the people who reported it.
- People go around the way, because it doesn't fit the software any more.
- Somebody wants all the data about them, or wants it deleted. A law can have a say in that, and it isn't covered here. Write down the day on which it came, because there can be a deadline. Delete nothing yet, and have a developer list what is stored about that person. When the owner asks you whether they have to answer, don't give the question back. Say that you can't tell, and that somebody who knows this law can, with that list in hand. For a first answer in general terms, a small company can often ask for free: its country's data protection authority about data on people (in the United Kingdom, the ICO), the tax office about tax, and a chamber of commerce or a public office for small companies about contracts and the rest (in Germany the IHK, in the United States the partners of the SBA). An answer for their own case, on which they can rely, comes from a lawyer or a tax adviser.

## Done when

- The person can do what they needed to do, or knows why not.
- The sign from the way is there, and nothing beside it has changed.

## Then open

- `cache/incidents/repair_wrong_data.md`: data in the live system is wrong, and has to be corrected
- `cache/incidents/problem_management.md`: the same thing keeps failing
- `subjects/choose_among_wishes.md`: nobody ever offered it
- `cache/practices/secure_development.md`: who can get in, and who has left
- `cache/running/what_runs_out.md`: the domain, the bank card or a job is in the name of somebody who leaves
