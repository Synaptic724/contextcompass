# Repair wrong data: planning version

Purpose
- See that everybody who was touched gets put right, that the owner decides what only an owner can, and that nobody is forgotten at the end.

Use it when
- The harm has stopped, and people still have a wrong price, a lost order or a second charge
- The next order works, and somebody wants to close the ticket
- A developer brings a list of cases

## Don't use it when

- It still goes wrong. Open `subjects/when_it_breaks.md`.
- One record is wrong, and the software has a way to correct it. Open `cache/running/requests.md`.

## Ask first

Ask the developer:
- What shows when the first wrong one happened?
- Which record does the list come from, and which hours and ways in does it cover?
- What has left the system: money, messages, files?
- Which cases has somebody changed since then?
- Which ones are unknown, and who could answer?
- Who is about to act on a wrong value, such as a delivery tomorrow? They come first.

## The rules that make it what it is

- **The window opens when the fault first reached people, and not with the first complaint.**
- **Compare by identity, and not by count.** One lost and one doubled give the same total.
- **No answer and no entry mean "unknown". An unknown case stays on the list, and nobody does it again.** Tell that to whoever answers the phone, too.
- **What has left the system needs an action of its own, with a yes of its own.** A yes to correct 41 orders isn't a yes to send 41 mails.
- **The yes names the version of the program, the place and the list. When the list grows, it takes another yes.**
- **New work starts first. What was held back waits for a decision on each case.**

## What the owner decides

| The question | What you bring |
| --- | --- |
| What is right for each kind of case? | The kinds, how many cases and how much money each one has, and a real example. The odd cases one by one |
| Do we pay back, ask for more, or let it go? | What each way costs, and what customers would hear |
| Somebody counts on the wrong result. Does it stay? | Each case by itself |
| It's unknown. Do we wait, or do it again? | What a second one would do, and what none would do. A second reminder usually does less harm than none. With money it's the other way round: hold it, and ask |
| May the repair run? | One sentence: "Run price repair 2 on the live shop, for the 41 orders on the list of May 4." The owner says it to the developer who runs it |

What a law asks for after a wrong charge or a wrong invoice isn't covered here. Ask the owner.

## Who tells whom

| Who hears it | What | From whom |
| --- | --- | --- |
| Everybody who was touched | What was wrong, what happens now, whether they have to do something, and where to ask. Not what broke inside | You write it. The owner agrees, and sends it |
| Somebody who doesn't answer, and could still act on the wrong value | The same, by phone, on an agreed day | The owner, or a person they name |
| Whoever has taken the wrong numbers out, such as the bookkeeper | Which ones change, and to what | The owner |
| Whoever reported it | How it ended | You |

## How to run it with this team

1. One developer makes the list and runs the repair. Another agent reads the program first, and checks the result afterward, from another record.
2. With only a few cases, and a screen that can correct them, nobody writes a program. The list, the owner's yes and the check stay.
3. Put all questions to the owner at once, with a proposal for each kind (`working/put_a_decision_to_the_owner.md`).
4. Look at the unknown cases every time. Each one has somebody who asks, and a date.
5. The ticket has order numbers. Names and phone numbers are in the private folder.

## Watch for

- **"It works again."** That's the next order. The 41 from before belong to nobody until the list says who has them.
- **A case that is right today.** The customer may have waited a week for it. It stays on the list.
- **A repair at night.** What the team may do alone is meant for stopping harm. It covers changing people's data only when `live_system.md` says so.

## Done when

- Each case is right again, or the owner has decided that it stays, or somebody has taken it.
- "Taken" means that they wrote so themselves, with the next date and with what would bring it back.
- No case has left the incident while somebody still counts on an unsure result, such as a delivery tomorrow.
- Everybody who had to hear it has heard it.
- The ticket says what nobody knows, such as how many people gave up before they could order.

A new case from the same hours opens the ticket again.

## Then open

- `subjects/tell_people.md`: for the words
- `cache/incidents/problem_management.md`: for why it happened
- `cache/incidents/security_incident.md`: somebody changed the data who shouldn't have
