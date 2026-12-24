# When a piece takes too long

Purpose
- Find out what holds a piece up, and end it with a decision, before it has used up everything behind it.

Use it when
- "Nearly done, only the last test", for the second time.
- A piece that was meant to take a morning is still open days later.

Steps
1. Don't ask how far it is. Ask what works today that didn't work at the last look, and which question is still open.
2. Look for what holds it up:

| What you find | What helps |
| --- | --- |
| The same thing has failed twice | It stops trying. A fresh agent gets the facts and what was tried, and not the theory. The developer has `subjects/find_the_cause.md` |
| Something new turns up every day | It's too big. The developer says where it could be cut, and you cut it ("When it doesn't go straight through" in `team/build_loop.md`) |
| Its window is full of tries | `subjects/how_much_an_agent_can_carry.md` |
| It gets compacted again and again, and reads everything anew each time | `/autocompact 1m` is missing for its model, mostly after a change of model (`team/settings.md`) |
| The design doesn't fit | A pushback. Only what rests on it waits |
| It waits for somebody | The table in `subjects/keep_work_flowing.md` |
| It has grown past its ticket | `working/guide_an_agent.md` |
| All that's left is needed, and somebody knows how to do each thing | One fixed amount more |

3. Say now what happens when that amount is used up. Unfinished code comes out or gets switched off, and the ticket says what was tried. Then whoever takes the next step begins with that.
4. Look at the pieces that are like it. Estimate them again, before they surprise you too.
5. When a promised day moves, the owner hears it today (`subjects/forecasts_and_promises.md`).

Write down
- On the ticket: what works, what doesn't, what was tried, the amount that is left, and what happens then.

Stop when
- Nobody can say any more what the piece is for. Then it's the owner's question whether to go on (`cache/managing/which_one_fits_going_on_or_stopping.md`).

Done when
- The piece is finished, smaller, or stopped, and everybody who waits for it knows which.
