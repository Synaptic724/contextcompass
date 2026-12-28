# Switching something off: planning version

Purpose
- Take something off the live system in an order that leaves nobody with an open claim, and nothing that still runs or costs money.

Use it when
- The design says that something ends, and nothing takes its place.
- An old version, a switch or a trial has reached the day on which it goes.
- The whole software ends, and its service ticket with it.

## Don't use it when
- It does harm now: `team_onboarding/default/software_development/general/team/incident_loop.md`. Ending it for good comes later.
- The design doesn't say yet who is owed what. The architect settles that with the owner first.
- Nobody ever used it, and nothing leans on it. Then it's one small piece like any other.

## Ask first
- "Which contracts, accounts and dates hang on it?" Ask for the notice and the next renewal. The supplier has to stay until its last open case is settled, and the plan counts back from there.
- "Who tells people, by when, and what can they do instead?"
- "Who answers when somebody comes long after the end?" That's a person with a name, and not a mailbox.
- "Who may end the contract?" Often that isn't the one who talks to the supplier every day.

## The rules that make it what it is
The architect and the developer work by the same rules, in the same words.
1. **New use stops first. What is open goes on until it's settled.**
2. **An empty list today proves nothing.** Somebody can still come tomorrow with something from before.
3. **It goes only when you can show that nobody uses it.** A date forces the question. Evidence answers it.
4. **No answer means unknown.** Settle it while the one who knows can still be asked.
5. **What can't come back goes last.** First the code and the jobs, then the data, then the accounts and the contracts.
6. **Whoever is owed something has one place to ask, until the end.**

## How to run it with this team
**Plan.** Cut it into these pieces, in this order:

| Piece | Who | To be shown before the next one |
| --- | --- | --- |
| 1. Move out what others lean on. Start to count who calls it | Developer | The rest does its work without it, such as one run of the invoices |
| 2. Tell people | Owner, with your text | Companies have agreed to the day. Everybody else has heard it, and knows what to do instead |
| 3. Stop new use | Developer | Somebody tried every way in, and was refused with the agreed words |
| 4. Finish what is open | Whoever has each case | Each case is done, or somebody else has taken it and said yes |
| 5. Settle what is unknown | Developer, with the supplier | No case is left that nobody can explain, and the last day to come back is over |
| 6. Take it out. The stored data goes one release later | Developer | Nothing calls, writes or sends any more. Code, jobs, settings and alarms are gone |
| 7. End accounts and contracts | Owner | The old access was tried and refused. The last bill is paid |

Months can pass between 3 and 6. By then, every agent who knew about it is gone. So all seven have their tickets from the start, and their days stand on the service ticket.

**Get ready.** Pieces 3 and 6 are releases. Each one takes the owner's yes for that action in that place, unless a line in `special_instructions/live_system.md` covers it. Deleting stored data is an action of its own, with its own yes. Piece 6 is ready only when the count has run long enough to catch the rare callers, such as a yearly report.

**Look.** On each of those days, ask for three numbers: how many still call it, how many cases are open, and how many are unknown. They tell you whether the day still holds.

**Replan.** Bring it to the owner when:
- Somebody still uses it shortly before the end. The owner moves the day, helps them across, or refuses them and knows what it costs.
- The supplier stops earlier than the last case can come. Then you need a longer, smaller agreement for the old cases only, or somebody who takes them over together with the records.

**Close.** Look once more when the supplier's next bill would be due. Has one come, does anything still write, does an old login work? Then bring the service ticket up to date. When the whole software ends, that ticket closes last, once nobody is owed anything. Until then, the person who answers for the software stays, and so does the place where people ask.

## What changes for the other roles
- **Architect:** changes the design first. It says who is owed what, and what the part still answers in between.
- **Developer:** makes two releases out of it. The first one stops new use, and a later one takes the part out.
- **Design engineer:** after the first release, the docs say "takes nothing new, still answers for old cases". After the last one, it's gone from all of them, "Running It" too.
- **Owner:** sets the last day, agrees to the words, ends the contracts, and says what is kept. What a law asks for isn't covered here, so they have to find out.

## Watch for
- It stops after piece 3. The part stays in every release, somebody pays for it, and nobody looks again.
- An announcement that counts as a yes. Companies that rely on it agree to the day.
- The contract that ends on the day of the last sale. The last question to that supplier comes later.
- A group that nobody listed, because nothing was open for it.

## Done when
- Nobody is owed anything, or a person has taken over what is left and said yes.
- Nothing runs, writes, sends or costs money any more, and somebody has looked.
- The design says why it ended.

## Then open
- `subjects/tell_people.md` for the words.
- `cache/promises/suppliers.md` to leave a supplier.
- `team_onboarding/default/software_development/general/team/release_loop.md` for pieces 3 and 6.
- `subjects/look_after_a_live_service.md` for the service ticket.
