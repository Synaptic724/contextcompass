# Use-case-driven design: docs version

Purpose
- Keep every ending of a case findable: in the design, in the code and in a test.

Use it when
- A design entry or a ticket names a case, or says `use_case_driven`.
- You describe or compare a flow that can be refused, repeated or interrupted.

What to write down, and what shows that the code has left it
- Name the flow after its case, in the design's words: "Take a place in a club", not "the sign-up endpoint".
- For each flow, write down the entry in each channel, the part that decides, every writer of the same facts, what is stored, what is sent, and how somebody finds the result later.
- Give each ending one line: its number, what changes, what stays, the code that does it, and the test that shows it. Say where that test ran. A simulation is written down as a simulation.
- Write which record stands behind each status word. If the code uses "confirmed" for two things, write down both.
- In a patch, name the endings that will change, and what older records and requests will mean.
- The code has left the case when:
  - An ending has no code or no test, or the code has an ending that the case doesn't know.
  - A move is a cancellation followed by a new booking.
  - A channel, an import or a script writes past the guard.
  - A refusal leaves something behind, or its test reads only the error message.
  - A message goes out before the commit.
  - A timeout is shown as a refusal, or starts a new request.
  - A lookup creates something, or shows today's state as the old result.
- Flag it with the number of the ending. If the case is clear, it is a defect for the project manager. If the case doesn't say, it is a missing decision. Take it to the architect. If nothing shows what happened, write "not observed", and not "wrong".
