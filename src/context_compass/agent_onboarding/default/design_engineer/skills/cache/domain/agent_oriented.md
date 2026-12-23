# Agent-oriented design: docs version

Purpose
- Record who may choose, who holds open work and what counts as proof, so that drift from the design shows.

Use it when
- A design entry or a design ticket names agent-oriented design, an award, the holder of a case, or a protocol between parties.

What to write down, and what shows that the code has left it

| Write down | The code has left it when |
| --- | --- |
| Each participant: its goal, its choice, what it may read and change | An "agent" only passes messages on. Or it writes a record that it should ask another part to change |
| Each protected fact: the one operation that changes it, and all routes to it | An import, a script or a screen changes it another way |
| Each case: who holds it, and when a handover counts | Two workers can move it. Or a handover counts before the successor accepts |
| Each message and timer: its handler | A reply has no handler. Check the answer to a later question first |
| Each result: what it proves. "Accepted for sending" isn't "delivered" | A receipt closes a case. Or a timeout is shown as a refusal |
| When a second award may go out | It follows a timeout or an empty lookup |
| Who sees private details, and from when | They are in a question to all parties, or in a log |
| How open cases are read after a change | An old message without the new field gets the new meaning |

- The design itself changes when a party gets a new right, a dependency goes away, an offer covers more, or a message gets a new meaning. Take that to the architect. A new index, queue or wording is only code, as long as the cases, the rules and the effects stay the same.
- To compare, start at the operation that changes the fact. Follow each route that writes it, each route that reads private details, and one case with a lost reply from its saved key to the screen. Class names prove nothing.
