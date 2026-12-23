# Read a report

Purpose
- See whether the proof is there, and who still has to look, without judging the code yourself.

Use it when
- An agent says "done", "fixed" or "all tests pass".
- A report sounds good, and shows little.
- "Is this right?", and you can't read code.

Steps
1. Ask three questions. None of them needs code. Which commit is it? What ran, and was it against the real thing or a stand-in? What did nobody show? When part 5 or 6 of the ticket is empty, it goes back with that one question.
2. Hold each sentence against what it proves:

| It says | What that proves | What is still open |
| --- | --- | --- |
| "All tests pass" | These cases, on this version | Everything that has no test. Did the new one fail before the change? |
| "Fixed" | Nothing, until the case from the report works | Does it work for the person who reported it? |
| "It should work" | Nobody has run it | All of it |
| "Robust, production-ready" | Nothing | Which case was tried that would break a weak version? |
| "Merged", "installed", "live" | Three different things | Which of them is it, and who has it? |

3. Choose who looks by what is claimed. What a user sees: you, by doing what a user does (`working/let_somebody_try_it.md`). Whether it keeps the design: the architect. The code itself: a second developer, with `subjects/read_a_change.md` from its own folder.
4. Ask that second one for a case that breaks it, and not for a verdict. It gets the rule and the expected result first, and the report last. The expected result comes from the design or from the owner, and never from whoever built it.
5. Look closer when it's about money, stored data or who may see what, when it's a new agent's first piece, when the piece came back once, or when a large piece has "nothing open" and "nothing surprising".

Write down
- On the ticket: what was shown, who looked, and what nobody has shown.

Stop when
- You're about to say that the code is right. You see that the proof is there. Somebody else says what it's worth.

Done when
- Every claim in the report has its proof, or stands under "Still open".

Watch for
- Two agents that agree, because the second one has read the first one's reasons.
- A box that is ticked, with no commit and no output beside it.
- Reports from one agent that stay thin. That's `working/guide_an_agent.md`.
