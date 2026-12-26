# Pass on a rule

Purpose
- Turn a rule that the owner says once into one that every agent keeps, also next week.

Use it when
- The owner says "from now on", "always", "never", or "nobody does this without asking me". Also when another role has heard it.

Steps
1. Say it back in one sentence, and ask one question with a case at the edge: "Also for a typing error on the payment page?"
2. Look whether it clashes with a rule that is there. When it does, the owner says which one counts.
3. Put it where everybody reads it who has to keep it:

| It's about | It goes in |
| --- | --- |
| What every agent does, always | A file in the project's `special_instructions/` |
| What only one role does, always | A file in `special_instructions/<role>/`, such as `special_instructions/architect/`. The folder has the role's name from the table in `SKILLS.MD`, and only that role reads it |
| What may go live, or be done on the live system | `special_instructions/live_system.md` |
| Methods, the cycle, or how much design comes first | The config |
| What the software has to do, or one part has to keep | The design. The architect writes it (`working/change_a_design.md` in its folder). When the owner said it in the architect's chat, that's under way already |
| Only this plan | The plan ticket |
| Who decides, such as "from now on ask my daughter" | The list at the top of the HLD. Open `subjects/when_two_people_decide.md` first, because they may not mean every decision |

4. Write the words that the owner has agreed to, the day, and until when it counts, or when somebody looks at it again.
5. Ask whether something can hold it better than words: a check that goes red, a right that is taken away, or a question in Claude Code's own settings. Only the owner changes those.
6. Tell every agent that is running. They've read these files at their start, and won't open them again by themselves. Say what it means for the ticket that each one has.
7. Answer the owner: where it stands, from when it counts, and what it changes in the work that is under way.

Write down
- The rule in its place, and a comment on each open ticket that it touches.

Stop when
- It doesn't come from the owner. Then it's a wish.

Done when
- An agent that starts tomorrow knows it, without anybody telling it.
- Nobody still works by the old rule.
