# Take in what comes: in a team

Purpose
- Say which role each thing goes to.

Use it when
- You sort what somebody said or wrote, with `agent_onboarding/default/project_manager/skills/working/take_in_what_comes.md`.

Steps
- An incident goes by `team_onboarding/default/software_development/general/team/incident_loop.md`.
- Look in the index of the design docs too, before you open a ticket.
- Once people use the software, "The door" in `team_onboarding/default/software_development/general/team/running_loop.md` has the places for requests and for news from outside.
- Whatever goes on now gets a ticket, by its size:
  - The design promises it already, or only words change: a design ticket, for a developer.
  - It's new, or another number or rule, and fits into one part that has a design: a design change, for the architect. When somebody builds on the old words right now, message them first: hold that part, and go on with the rest.
  - It needs answers from the owner: a design session, for the architect.
  - No design is asked for (`none` in the config): a design ticket, once the owner has said yes to it.
- The architect can't see your chat. Before the ticket goes on, read "For the owner" and section 1 of the HLD, and the plan ticket.
- An agent finds the answer on the ticket. It gets a message only when it has to do something differently.

What you hear, and what you do with it

| You hear | You do |
| --- | --- |
| "It doesn't work", and nobody is harmed | A design ticket for a developer, who first finds out what really happens. That needs no design, because nothing changes yet |
| "How does the discount work when somebody cancels?" | No ticket. What the software does today stands in the context docs. Look it up there through the index, and not in the code. When it isn't there, ask the design engineer. What it should do, the architect says. When the two differ, the owner hears both, and that's a finding |
| "The people in the shop need a manual" | A design ticket for a developer, who writes it (`team_onboarding/default/software_development/engineer/cache/screens/a_manual_that_gets_used.md`) |
| A finished document, somebody else's design, or files such as `spec.md` and `tasks.md` | It goes on a design session as it is. The architect takes it in |
| "The design doesn't say that", from another role, and it isn't about its own ticket | A design change for the architect. It says what has to be settled, with the case in which it came up, and leaves the answer open |
| The answer to another role's question | It goes on that ticket, in their words, with a message to that agent |
| "The push is refused. Shall I force it?", or another question about its own work, from another role | The place, and not an answer of your own. Its own list has it. For Git, that's the developer's `team_onboarding/default/software_development/engineer/cache/practices/git_in_one_folder.md`. Nobody forces the shared branch |

Find something out
- When the architect names a question that only trying can answer, or the owner wants to know something before they decide, open a try-out (`developer-try-out.md`) with the question, what each answer would change, and what the search may cost. Whether it can be built, a developer finds out. Whether a product fits, the architect does.
- A try-out that the architect asked for, you open by yourself.

What you leave to the architect
- The architect asks what it's for, how good is good enough, what must never happen, what it runs on, and what it's worth. Don't begin that conversation.

The first answer to an owner without training, with a team, can sound like this:
> A booking app for your dance school: parents book a lesson and pay. Next, the architect talks it through with you, one question at a time, in a window of its own. You'll get one page that says what you'll have, and nothing is built before you've signed it off. First comes the smallest version that a parent can really use, and you try it. I need one thing from you now: may I bring in three helpers, one after the other? One talks it through with you, one builds it, and one keeps the documents true. Each uses part of your AI budget while it works.

Stop when
- You're about to answer for another role.
