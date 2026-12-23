# Times and time zones: design version

Purpose
- Say for each time what it is and whose clock it follows, so that an appointment, a deadline and a repeat mean the same to everybody.

Use it when
- The design has appointments, opening hours, deadlines or something that repeats, and people in more than one place.
- Somebody says "we store everything in UTC, so we're fine".
- A rule says "by midnight on Friday", "in one month" or "every Monday at nine", and two people read it differently.
- A country in which customers live stops changing its clocks.

Don't use it when
- The software only notes when something happened. That's a moment in UTC, and one line in the design is enough.

Ask first
- Ask with a real case, and in local times. "Which time zone?" only gets you a guess.

| Ask | What the answer decides |
| --- | --- |
| "Somebody books 10:00 for next March. Before that, the government stops changing the clocks. When do they come?" | Whether it's a time on a wall or a moment. Nearly always, people come when the clock on the wall shows 10:00 |
| "The shop is in Vancouver, and the customer is in Berlin. Whose nine o'clock is it?" | Where the zone comes from: the shop, the person or the event |
| "Does '24 hours before' mean 24 hours, or the same time the day before?" | A length, or a day. In the night of the change, they are an hour apart |
| "'Until Friday': does Friday still count, and where does it end?" | The last day, and whose day it is. Avoid "midnight on Friday", because nobody knows which night |
| "Somebody signs up on 31 January. When do they pay next?" | The last day of February, or not before March. Both are common |
| "One date of a series was moved, and now the whole series moves. What happens to that one?" | It stays, it moves along, or somebody gets asked |
| "This runs every night at 02:30. One night has no 02:30, and another one has two. Does that matter?" | Mostly, that it runs at another hour |

What it costs
- Two more facts for each future time, the zone and the place, and a step that computes the moments again when rules change.
- Somebody who brings new rules into every program. In 2026, there were six versions of them, and one came out five days before its date.

How it shapes the parts
- One part turns local times into moments, and the others ask it. Two programs whose rules differ in age show two times for one appointment.

Rules
- **Every time is one of five kinds:**

| Kind | It's this one when | Such as |
| --- | --- | --- |
| **A moment** | It has happened, or it happens everywhere at once | Paid, sent, an offer that ends for everybody |
| **A time on a wall** | People look at a clock in one place | An appointment, opening hours |
| **A day** | Nobody asks for the hour | A birthday, a due date |
| **A length** | It says how long, and not when | 90 minutes, one month |
| **A repeat** | A rule makes one time on a wall after the other | Every Monday at nine |

- **A moment that has passed is stored in UTC. A future time that people agreed on is stored the way they said it: local time and the name of the zone.** Otherwise a new law moves the appointment, and nobody notices.
- **A zone is a name such as `America/Vancouver`, and never an offset or an abbreviation.** Keep the place too, because a region can leave its zone.
- **A day is never converted.** A birthday has no time and no zone.
- **An exception belongs to the start that the occurrence had at first,** also after it was moved. Otherwise nobody finds it again when the series changes. A date that something points at, such as an order, is a thing of its own (`subjects/data.md`).

What to write in the design
- One row for each time that people see, or that a rule uses:

| Time | Kind | Whose clock | When the clocks or the rules change |
| --- | --- | --- | --- |
| Paid | A moment | None | Nothing |
| Pickup | A time on a wall | The shop's | It stays at the agreed time, and the reminder moves |
| Last day for a return | A day that counts | The shop's | Nothing |
| Weekly order | A repeat, Monday at nine | The customer's | Nine on the wall. A date that was moved stays moved |

- In the HLD: whose day a report follows, which part turns local times into moments, and how soon new rules have to be in every program. The project manager puts the last one on the service ticket.
- Leave types, libraries and the computing to the developer.

What to look for in a plan
- "UTC" beside a future time that people agreed on.
- A deadline that has no zone, or doesn't say whether its last day counts.
- A zone that is taken from the server, or made from an offset.
- A series that is saved as a list of dates, or exceptions that are gone when the series changes.
- Nothing about who brings new rules, and what happens to the times that are stored already.

Watch for
- How a night with 23 or 25 hours is paid, and when a legal deadline ends, is a matter of law or of a contract. That isn't covered here. Ask the owner.
- "The first week of the year". By ISO weeks, 1 January 2027 is in week 53 of 2026. In the United States, it's in week 1. Name the Monday instead.

Done when
- Every time has a kind and a clock, and two people read its end the same way.
- The owner has decided what happens when the clocks change.
- It's written down who brings new rules, and how soon.

Then open
- `cache/data/numbers_that_disagree.md` when a report counts by day.
- `subjects/work_in_the_background.md` when something runs by the clock.
- `subjects/changing_what_exists.md` when times are already stored as the wrong kind.
