# Turn a design into tickets

Purpose
- Cut what the owner has agreed to into ordered pieces that each give a result.

Use it when
- The owner has agreed to what it should be, such as a design that they signed off, an outline or a list of what's wanted.

Don't use it when
- It's only one piece. Open its ticket, and write there the promise, the day, and who puts it live. When it's meant to make something better, add the number today, and who looks on which day whether it changed (`cache/running/did_it_help.md`). When nobody has counted yet, that comes before the change. It needs no plan ticket of its own. When one is open, as in a project that you took over, the piece stands there.

Open first
- What was agreed, with its dates, limits and money.
- From the second plan on, the last close-out ticket. Which change was this plan going to try, and on which piece?

Steps
1. When another plan is running already, open `subjects/several_plans_at_once.md` first. Check which cycle this plan uses, and that the settings fit together (the list below). When nobody has chosen one yet, `subjects/choose_how_to_run_the_work.md` comes first. If two settings clash, ask the owner first.
2. List everything that was agreed and isn't there yet. That's what has to be built. Add what no check shows yet, the known differences that the owner wants fixed, the open questions, and the risks that the owner wants closed, each with the date or the gate that it has to be closed for.
3. Ask the owner how big a piece should be, if they haven't said: small ones that are each checked alone, or one big change that is tested once. An owner without training can't know that. Then take the smallest pieces that still give somebody a result, and don't ask.
4. Cut it into pieces that each give a result somebody can use or check, also when that touches more than one part. Write with each piece which lines of what was agreed it builds.
5. Work out what each piece needs first. Pieces can run side by side when they change different rules and different files, and don't wait for each other.
6. Write down what was promised: what, to whom, by when, what you expect today, how late is fine, and who may change it. From now on, the days stand here, and no other document repeats them. Write down who puts it live, and when. Add what it may cost (`subjects/what_it_costs.md`), and the few things that could go wrong, each with its sign and its answer (`subjects/forecasts_and_promises.md`).
7. List what only the owner can do or get, each with its piece and its day (`working/put_a_decision_to_the_owner.md`). What a store, a payment company or another outsider has to grant goes out today (`cache/running/what_takes_weeks.md`). Before the first pieces start, ask them two questions, and write the answers on the plan ticket. Who puts it live, and under which rules? The rules belong in `special_instructions/live_system.md`. When that file isn't there yet, draft it, and let the owner agree to it. And what is the number today that this plan should change? What was agreed may say it, or when somebody counts. If it doesn't, have it counted now, and write down how. Once people use the new version, nobody can count how it was before. `cache/running/did_it_help.md` says how to count.
8. Show the owner the order, and settle on which day they hear from you ("Without being asked" in `working/say_where_it_stands.md`).
9. Put every piece on the plan ticket, and open tickets for the first few only. The rest will change. Until a piece has a ticket of its own, it points to the plan ticket.
10. Ideas that the owner didn't agree to go on the plan ticket, under "Not in this plan".

Settings that clash
- `scrum`, `xp`, `shape_up` or `evolutionary` with `required_before_code: whole`. The design would be fixed before anybody has seen a result.
- `waterfall` or `v_model` with anything but `whole`. Their phases rest on a design that is signed off first.
- `shape_up`, `hybrid` or `spiral` with `none`. Each of them needs some design before the work is agreed.
Say which two clash and what would go wrong, and ask the owner. Don't choose by yourself.

Write down
- The plan ticket.

Stop when
- Something isn't covered by what was agreed. Ask the owner, or whoever decides what it should be.
- A piece rests on a draft. It gets its place in the order, and starts after the owner's yes.

Done when
- Everything on the list of step 2 is in a piece, or was left out on purpose. What the owner doesn't want any more is marked as dropped.
