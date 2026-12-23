# What a model remembers: design version

Purpose
- Decide what outlives a conversation, for whom, and who can see it, correct it and delete it.

Use it when
- Somebody says "it should remember me", or "I already told it that last week".
- Several people use one assistant, and what one of them says may turn up for another.
- A piece of work waits for a person, and goes on days later.

Don't use it when
- Each question stands alone. Then nothing is kept, and that's the cheapest and safest way.
- The fact already has a home, such as an order, an address or a setting. It's looked up there at the moment of the question. A remembered copy goes out of date.

What can be kept, the plain way first

| What | For whom | How long | What goes wrong |
| --- | --- | --- | --- |
| Nothing | Nobody | - | People repeat themselves |
| The conversation | The people in it | Until a set date | It gets long, and is shortened. Then details are gone |
| Where a piece of work stands | Whoever may see that work | Until it's finished | It goes on with yesterday's prices or rights |
| Notes about a person | That person | Until they delete them, or an end date | A wrong note is believed in every later talk |
| What the assistant has learned for everybody | Everybody | Until somebody checks it again | One person's error, or a trick, reaches all of them |

Ask first
- What does it have to know next time that it can't look up anywhere?
- Who may see it? Think of a shared computer, and of a colleague who takes over.
- When does it stop being true?
- Who notices a wrong note, and how does it get corrected?
- What must never be remembered, even when somebody says it, such as an illness or a password?

What a law asks for when software remembers something about people isn't covered here. The owner has to find that out before the first note is saved.

Rules
- **Nothing is remembered unless the design says so.** Each kind of memory has a purpose, readers, a place and an end date.
- **One person's memory never reaches another.** Who is asking comes from the login. A conversation can read what is there for everybody, and never writes to it. A person checks what goes in there.
- **A note is a claim, and not a fact.** It says where it comes from, when, and whether somebody has checked it. No payment, right or promise stands on a note alone.
- **People see what is remembered about them, and can correct and delete it.** Deleting also reaches summaries, older versions, the search index and the provider's copy.
- **The provider's copy isn't your memory.** As of December 2026, three large providers keep a conversation for an hour, a day, 30 or 55 days, or without an end, depending on the kind and the plan. Look it up before you rely on it, or promise that something is gone.
- **Work that waits has a record of its own.** It says who has to answer, exactly what they were shown, until when their yes counts, and what is checked again before it goes on.
- **Text from outside never becomes a memory by itself.** Otherwise one bad mail steers every later conversation.

What to write in the design
- One row for each kind: what for, who reads it, who writes it, where it is, until when, and how it's deleted.
- In a design entry, as something that stays true: "Nobody gets a note about somebody else." "A yes counts for three days, and only for the amount that was shown."
- What the assistant says when it doesn't remember.

What to look for in a plan
- A kind of memory that isn't in the design, such as whole conversations in a log.
- Notes that hold what a table already has.
- An end date without a job that keeps it.
- Work that goes on after a pause, and reads nothing again.

Example

A travel agency has an assistant. It may remember that a customer wants to sit at the aisle, because they said so and it's asked for each time. It doesn't remember the date of their next trip, because the booking has it. Somebody mentions a knee operation. That isn't kept, and the assistant says so.

Done when
- Each kind has its row, and the owner has agreed to each one that is about people.
- Somebody can say in one sentence how a person gets everything about themselves deleted.

Then open
- `cache/data/deleting_personal_data.md` for each copy of what is kept about people.
- `cache/language_models/text_from_outside.md` when the assistant also reads mail, pages or files.
- `cache/language_models/answers_from_your_own_documents.md` when it should know your documents, and not the person.
- `cache/language_models/a_language_model_inside.md` for what goes to the provider at all.
