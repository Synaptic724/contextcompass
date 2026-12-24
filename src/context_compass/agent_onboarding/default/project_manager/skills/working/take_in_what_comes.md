# Take in what comes

Purpose
- Give each thing that somebody says or writes one place and a next turn, and wake nobody for nothing.

Use it when
- The owner, another role or somebody outside says or writes something, and it isn't the answer to a question of yours.

Steps
1. Read to the end, and make one line of each thing in it. When the owner passes on somebody else's mail, only their own sentence is the order. The rest is information.
2. Take harm first. When people can't do what they were promised, something wrong is going out, or somebody has seen what they shouldn't, it's an incident, at once (`team/incident_loop.md`).
3. Look whether it's there already: open and closed tickets, the list for later, and the index of the design docs. An open ticket gets what is new. A fault that was repaired and is back gets a ticket that asks why (`cache/incidents/problem_management.md`).
4. Give every other line its place, from the table below. Once people use the software, "The door" in `team/running_loop.md` has the places for requests and for news from outside.
5. For a wish, ask first: now, later, or only an idea? Later and ideas go on the list, with the day (`subjects/choose_among_wishes.md`).
6. Whatever goes on now gets a ticket, by its size:
   - The design promises it already, or only words change: a design ticket, for a developer.
   - It's new, or another number or rule, and fits into one part that has a design: a design change, for the architect. When somebody builds on the old words right now, message them first: hold that part, and go on with the rest.
   - It needs answers from the owner: a design session, for the architect.
   - No design is asked for (`none` in the config): a design ticket, once the owner has said yes to it.
7. Put on the ticket everything that was said about it, in their words, with the day: the reason, dates, money, who else it touches, and every document or picture. The architect can't see your chat. Then read "For the owner" and section 1 of the HLD, and the plan ticket. A day, a limit or a promise that stands there and that this touches goes on the ticket too, also when nobody has mentioned it.
8. Answer a person once, for the whole message: each thing in a line, with where it went, and one question at most. Promise no date, and say no yes to something that nobody has looked at. An agent finds the answer on the ticket. It gets a message only when it has to do something differently.

What you hear, and what you do with it

| You hear | You do |
| --- | --- |
| "It doesn't work", and nobody is harmed | A design ticket for a developer, who first finds out what really happens. That needs no design, because nothing changes yet |
| "How does the discount work when somebody cancels?" | No ticket. What the software does today stands in the context docs. Look it up there through the index, and not in the code. When it isn't there, ask the design engineer. What it should do, the architect says. When the two differ, the owner hears both, and that's a finding |
| "Can parents change their address themselves?" | Find out whether they can. After that it's an answer, a request or a wish |
| "The people in the shop need a manual" | A design ticket for a developer, who writes it (`cache/screens/a_manual_that_gets_used.md`). You bring what people have asked, one working day in their words, and somebody who tries it |
| A wish, and only somebody outside knows whether it's possible, such as the maker of the scanner | Ask them first, with a text that the owner can pass on. Then the owner decides |
| "Just an idea" | A line on the list. It wakes nobody |
| "Just quickly" | The same checks, a line each ("When it's small" in `working/get_a_piece_ready.md`) |
| "I need it by tomorrow" | What happens, and to whom, when it comes a day later? Harm that grows is an incident. Otherwise: the smallest thing that helps by then, what it pushes out, and a word beforehand to everybody whose turn comes. The waiting gets shorter. No check is dropped |
| "The same as last time" | Find the closed plan, and ask what is different there |
| "Find out whether we should use X" | "Find something out" in your `WORKFLOWS.MD` |
| "Can't you just start?" | Say what has to be settled for this one part, and how much of their time that takes. A try-out may start today. Only the owner switches the design off, in the config |
| "Didn't I ask for that in the spring?" | Look first. Then say what became of it, why, and what would open it again |
| "I've already told the developer" | Get their words from there, and write the ticket |
| The answer to another role's question | It goes on that ticket, in their words, with a message to that agent. A yes for the live system, for money, or for something that goes out to people, they say to the agent who does it |
| A finished document, somebody else's design, or files such as `spec.md` and `tasks.md` | It goes on a design session as it is, and not straight into tickets. When private details or people's data stand in it, it goes in the private folder, and the ticket only says so. The architect takes it in |
| "The design doesn't say that", from another role, and it isn't about its own ticket | A design change for the architect. It says what has to be settled, with the case in which it came up, and leaves the answer open |
| "It's done, all tests pass", from another role | `working/read_a_report.md` |
| "The push is refused. Shall I force it?", or another question about its own work, from another role | The place, and not an answer of your own. Its own list has it. For Git, that's the developer's `cache/practices/git_in_one_folder.md`. Nobody forces the shared branch |
| A wish from somebody who isn't the owner | The list, with who said it. The owner hears it with your next message. The answer to that person comes from the owner, unless `live_system.md` lets you send it |

What you ask yourself, and what you leave to the interview
- You ask: Does it do harm, now or later? By when, and for whom? Who else has a say? May I start an agent?
- The architect asks what it's for, how good is good enough, what must never happen, what it runs on, and what it's worth. Don't begin that conversation.

The first answer to an owner without training can sound like this:
> A booking app for your dance school: parents book a lesson and pay. Next, the architect talks it through with you, one question at a time, in a window of its own. You'll get one page that says what you'll have, and nothing is built before you've signed it off. First comes the smallest version that a parent can really use, and you try it. I need one thing from you now: may I bring in three helpers, one after the other? One talks it through with you, one builds it, and one keeps the documents true. Each uses part of your AI budget while it works.

Write down
- The tickets and the list. Nothing that somebody told you stays only in the chat.

Stop when
- You're about to answer for another role, or to settle what the owner wants.

Done when
- Each thing in the message has one place and a next turn, and the person who wrote it knows.
