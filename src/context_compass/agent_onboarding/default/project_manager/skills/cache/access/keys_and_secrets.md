# Keys and secrets: planning version

Purpose
- Keep a list of all keys without the keys, so that a change or a leak reaches the right person within minutes.

Use it when
- Somebody asks "Who has the password for that?", and nobody knows.
- The first release needs its live keys.
- Somebody leaves who has seen live keys.
- A key stood in a commit, a chat or a log, and everybody waits for somebody else.

Don't use it when
- A person can't get in, or needs an account. That's `cache/running/requests.md`.
- A key only comes to its last day. That's `cache/running/what_runs_out.md`.

The list, in the private folder

| Name | What it opens, test or live | Which program uses it | Who can make a new one and switch it off | Where it's kept | Last changed, and how it went |
| --- | --- | --- | --- | --- | --- |
| `payments-live` | Taking and paying back money, live | The shop | The owner | The platform's store | March 3, no stop |

- **Never a value in it, and no part of one.** It names the store.
- Only the days go on the service ticket, under "What is due".
- When only one person can change a live key, ask the owner who else could, and how.

The rules that make it what it is
- **No agent makes, changes or switches off a live key without the owner's yes,** or a line in `special_instructions/live_system.md`. The yes names the key and the place. A wrong switch stops the shop.
- **A key goes straight from the provider into the store.** Never through a chat, a mail or a ticket, because copies stay there. If the owner sends one that way, it counts as leaked.
- **One key for each program and each place,** or nobody can say what a leak reaches.
- **When somebody leaves, every key that they have seen gets changed.** Closing their account isn't enough.
- **Otherwise a key changes for a reason, and once as an exercise.** The exercise shows whether the list is right. People's passwords never change by the calendar.

After a leak: whose turn it is

| Step | Who |
| --- | --- |
| Says so at once: the name, the place, since when. No value. Also when it was their own mistake | Whoever sees it |
| Opens the incident. A public ticket says only that there is one | You |
| Switches the key off, and puts a new one in the store | The owner, or whoever the list names |
| Gets the programs onto the new one, and shows that the old one is refused | Developer |
| Reads the provider's log for the whole time, and looks for new keys and users | Developer. The owner opens the log to them |
| Decides whom to tell. What the law asks for isn't covered here, and there can be deadlines | The owner, at once |

**"We deleted the commit" isn't the end.** It ends when the old key is refused and somebody has read the log.

How to run it with this team
- **Plan:** the live keys are a piece of their own before the first release: the list, the store, and one change that was tried in the test place.
- **Get ready:** a piece that needs a key isn't ready until its name is on the list and the test key is in the store.
- **Look:** go through the list when somebody leaves, and when a supplier comes or goes.

Done when
- For every live key, the list names two people, or the owner has accepted that there's only one.
- After a leak, every step in the table has a name and a time.

Then open
- `cache/incidents/security_incident.md`: somebody has used the key
- `cache/promises/suppliers.md`: the provider has to help
- `subjects/tell_people.md`: customers have to hear about it
- `cache/running/requests.md`: somebody leaves, and their own access has to end the same day
- `cache/running/what_runs_out.md`: somebody leaves, and the domain, a bank card or a job is in their name
