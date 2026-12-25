# Turn a design into tickets

Purpose
- Cut a signed-off design into ordered pieces that each give a result.

Use it when
- The owner has signed off a design, and with it the design patch for the first pieces.

Don't use it when
- It's only one piece. Open its design ticket, and write there the promise, the day, and who puts it live. When it's meant to make something better, add the number today, and who looks on which day whether it changed (`cache/running/did_it_help.md`). When nobody has counted yet, that comes before the change. It needs no plan ticket of its own. When one is open, as in a project that you took over, the piece stands there.

Open first
- The design patch, in its folder in `system_docs/patches/active/`. "For the owner" and section 2 of the HLD for dates, limits and money. And from the design engineer, which lines of the patch the code keeps already.
- From the second plan on, the last close-out ticket. Which change was this plan going to try, and on which piece?

Steps
1. When another plan is running already, open `subjects/several_plans_at_once.md` first. Check which cycle this plan uses, and that the settings fit together (the list below). When nobody has chosen one yet, `subjects/choose_how_to_run_the_work.md` comes first. If two settings clash, ask the owner first.
2. List every line of the design patch that the code doesn't keep yet, also in `architecture_design_patch.md`. That's what has to be built. Add each part and each goal in the HLD that has no file in the patch yet, because its piece begins with the architect. Add the checks that say "no test yet", the known differences that the owner wants fixed, the open questions at the end of `src_architecture_design.md`, and the risks in the HLD that the owner wants closed, each with the date or the gate that it has to be closed for.
3. Ask the owner how big a piece should be, if they haven't said: small ones that are each checked alone, or one big change that is tested once. An owner without training can't know that. Then take the smallest pieces that still give somebody a result, and don't ask.
4. Cut it into pieces that each give a result somebody can use or check, also when that touches more than one part. Write with each piece which lines of the patch it builds.
5. Work out what each piece needs first. Pieces can run side by side when they change different rules and different files, and don't wait for each other.
6. Write down what was promised: what, to whom, by when, what you expect today, how late is fine, and who may change it. From now on, the days stand here, and no other document repeats them. Write down who puts it live, and when. Add what it may cost (`subjects/what_it_costs.md`), and the few things that could go wrong, each with its sign and its answer (`subjects/forecasts_and_promises.md`).
7. List what only the owner can do or get, each with its piece and its day (`working/put_a_decision_to_the_owner.md`). What a store, a payment company or another outsider has to grant goes out today (`cache/running/what_takes_weeks.md`). Before the first pieces start, ask them two questions, and write the answers on the plan ticket. Who puts it live, and under which rules? The rules belong in `special_instructions/live_system.md`. When that file isn't there yet, draft it, and let the owner agree to it. And what is the number today that this plan should change? Section 1 of the HLD says it, or when somebody counts. If it doesn't, have it counted now, and write down how. Once people use the new version, nobody can count how it was before. `cache/running/did_it_help.md` says how to count.
8. Show the owner the order, and settle on which day they hear from you ("Without being asked" in `working/say_where_it_stands.md`).
9. Put every piece on the plan ticket and in your comment on the Plan Board, and open tickets for the first few only. The rest will change. Until a piece has a ticket of its own, it points to the plan ticket.
10. Ideas from the design session that the owner didn't agree to go on the plan ticket, under "Not in this plan". That ticket stays open, and the design session closes.

Settings that clash
- `scrum`, `xp`, `shape_up` or `evolutionary` with `required_before_code: whole`. The design would be fixed before anybody has seen a result.
- `waterfall` or `v_model` with anything but `whole`. Their phases rest on a design that is signed off first.
- `shape_up`, `hybrid` or `spiral` with `none`. Each of them needs some design before the work is agreed.
Say which two clash and what would go wrong, and ask the owner. Don't choose by yourself.

Write down
- The plan ticket, and your comment on the Plan Board.

Stop when
- Something isn't covered by the design. That goes to the architect.
- A piece rests on a draft. It gets its place in the order, and starts after the sign-off.

Done when
- Everything on the list of step 2 is in a piece, or was left out on purpose. The architect marks as dropped what the owner doesn't want any more.
