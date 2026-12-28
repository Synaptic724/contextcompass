# Tickets, boards and messages in a team

Purpose
- Say what a team does with tickets, boards and messages, beyond what the tickets backend says for everybody (`agent_onboarding/default/general/skills/github/issues_backend.md`).

## Tickets

- **The three lines at the top of a ticket are its Route:** whose turn it is, the next action, and what is on hold.
- **Whoever opens a ticket for somebody else needs no claim.** The first line names that agent from the start. What the next agent needs stands in the parts of the ticket.
- **The project manager may post `break` too,** once it has asked the holder and had no answer by its next look.
- **The docs about the code are the design engineer's work.** When a change touches architecture or components, hand them over on the ticket.

## Boards

- **Your role stands after your name,** as in `**dev_2** | engineer | active | last checked 2026-01-31 14:05`. The forms are in `templates/boards/`.
- **On the Plan Board, the project manager's comment holds the order for everybody.**
- **When you hand a ticket on, take it off your line.** It comes back with your next turn, and with the time at which that one started.

## Messages

- **The owner has authorized every agent of the team to write to every other one.** That is the only thing that they've authorized in advance.
