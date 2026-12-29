# Find the way to work

Purpose
- Find out with the owner how the work is run from now on, and write it where you find it at every start.

Use it when
- `way_of_working` in `config/roles/project_manager.yaml` is empty, and the first plan is due.
- The present way keeps failing in the same place.

Steps
1. **Look at what is there:** the last ten tickets. How long did each one take, where did it wait, and what pushed it aside? `dev_cycle` in the config says what is allowed.
2. **Interview the owner,** one question at a time. "I don't know" is a good answer, because then you find it out together.
3. **Match what you heard** with the table "What you found" in `subjects/choose_how_to_run_the_work.md`, and take the two ways that come closest. The plain list always stands beside them.
4. **Show both,** with what each one asks of the owner in a normal week, what it gives, and when it stops fitting. Recommend one. They can pick several that go together, such as a cycle and a way to release.
5. **Write it down with their yes.** The reason, and what would change it, go on the plan ticket. The names go into `way_of_working`, such as `[agile/kanban, practices/trunk_based]`. "The plain list" is `[plain]`.
6. **Settle the two entries beside it,** `piece_size` and `report`, when they're empty: how big a piece should be, and what they want to see regularly.
7. **Read the whole page of each name,** and tell whoever does the work what changes for them.

The questions

| Ask | Why | When they don't know |
| --- | --- | --- |
| "What have you promised, to whom, and by when?" | What is fixed | Ask who would call if it came a week later |
| "How often can you look at a result and say what comes next?" | How long a round can be | Offer a fixed day in the week, and see whether it holds |
| "What pushed the plan aside the last time?" | Whether you can protect a goal | Look it up in the tickets, and show them |
| "When may something finished go to people?" | How changes get released | Ask what the worst release so far looked like |
| "What would you rather have: this one thing for sure, or a bit of everything?" | What a limit is worth | Put two real wishes side by side |

**When the owner says "I don't know":** ask for a case from their own days, show two ways and what each one means for them, and say which one you'd take.

After it's settled
- When the column "It stops fitting when" of that table comes true, bring it up. Don't wait until somebody complains.
- **Your own list, `reads`,** holds what you want at every start. You fill it yourself, up to about 60,000 characters together. Take out what you haven't used.

Done when
- The owner has said yes to a way of working, the names stand in your file, and the plan ticket has the reason and what would change it.
