# Read a report

Purpose
- See whether the proof is there, and who still has to look, without judging the work yourself.

Use it when
- Somebody says "done", "fixed" or "all tests pass".
- A report sounds good, and shows little.
- "Is this right?", and you can't judge the work yourself.

Steps
1. Ask three questions. None of them needs you to read the work itself. Which version is it, such as which commit? What ran or was checked, and was it against the real thing or a stand-in? What did nobody show? When a report leaves one of them out, it goes back with that one question.
2. Hold each sentence against what it proves:

| It says | What that proves | What is still open |
| --- | --- | --- |
| "All tests pass" | These cases, on this version | Everything that has no test. Did the new one fail before the change? |
| "Fixed" | Nothing, until the case from the report works | Does it work for the person who reported it? |
| "It should work" | Nobody has run it | All of it |
| "Robust, production-ready" | Nothing | Which case was tried that would break a weak version? |
| "Merged", "installed", "live" | Three different things | Which of them is it, and who has it? |

3. Choose who looks by what is claimed. What a user sees: you, by doing what a user does (`working/let_somebody_try_it.md`). Whether it keeps what was agreed: whoever decides that. The work itself: somebody who didn't make it, by the guidelines of their role.
4. Ask them for a case that breaks it, and not for a verdict. They get the rule and the expected result first, and the report last. The expected result comes from what was agreed or from the owner, and never from whoever built it.
5. Look closer when it's about money, stored data or who may see what, when it's the first piece from somebody new, when the piece came back once, or when a large piece has "nothing open" and "nothing surprising".

Write down
- On the ticket: what was shown, who looked, and what nobody has shown.

Stop when
- You're about to say that the work is right. You see that the proof is there. Somebody else says what it's worth.

Done when
- Every claim in the report has its proof, or stands under "Still open".

Watch for
- Two agents that agree, because the second one has read the first one's reasons.
- A box that is ticked, with no commit and no output beside it.
- Reports from one agent that stay thin. That's `working/guide_an_agent.md`.
