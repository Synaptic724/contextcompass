# Push back on a design

Purpose
- Show with proof that a design doesn't fit, and get to an answer that both sides can stand behind.

Use it when
- You can't build what the design asks for, or it would break something that works. The design engineer uses it too, when a pair of documents disagrees. Two lines of the design that can't both be true are a pushback too: quote both.

Steps
1. Get the proof first: a failing test, the code, or a measurement.
2. Name the line of the design, and what is really there. Say whether it's doing harm right now, and what would stop that until it's settled. If it does, tell the project manager at once, because an incident comes first (`team_onboarding/default/software_development/general/team/incident_loop.md`).
3. Look for the decision behind it. There may be a reason you don't know.
4. Offer options with what each one costs. Leaving things as they are is always one of them.
5. Hold only the work that depends on it, and go on with the rest.
6. Don't give in because the architect sounds sure. Change your mind for a reason you could write down.
7. If you still disagree, agree on one test or example that would settle it for both of you. A developer runs it.
8. If that doesn't settle it, or it's about a promise, a limit, or a rule that always holds, write your side in a sentence. The architect puts both to the owner, yours word for word.
9. When your plan is a different one afterward, it goes back to the architect. When it only got smaller, a line on the ticket is enough.

Write down
- The pushback ticket, and a link to it on the design ticket.

Stop when
- It's settled. Then follow the answer, also when it went the other way.

Done when
- The held work goes on, and you've closed the pushback.
