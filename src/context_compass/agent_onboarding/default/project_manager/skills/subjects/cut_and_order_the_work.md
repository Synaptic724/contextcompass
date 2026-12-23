# Cut and order the work: planning version

Purpose
- Turn a design into pieces that each work from start to finish, in an order that shows the big mistakes early.

Use it when
- You turn an agreed design into tickets.
- Tickets are named after parts, such as "database", "rules" and "screens".
- Several tickets are closed, and nobody can do anything new yet.

Don't use it when
- The whole change is one small result that can be built and checked in one go. One ticket is enough.

Ask first
- The owner: What do you need to be able to do first? What would make you accept it, and what stays outside?
- The owner: How big should a piece be? Say what each size costs. Small pieces show mistakes earlier, but each one goes through the whole round of plan, check, patch, build and docs. Big pieces save rounds, but they're harder to check, and one late failure holds up everything in them.
- The developer and the architect: What could sink this plan? Which join have we never seen working? Owners don't always see what is hard, and developers don't always see what is worth most. Ask both.

The rules that make it what it is
1. **Start from results, not from tasks or parts.** Write who can do what afterward, and what would make it acceptable. The design tells you what belongs to the result. It doesn't tell you the order. And a list of coding tasks forgets what nobody codes, such as a supplier's answer or a person who can take over.
2. **Cut through all the parts.** Each piece is a vertical slice. It goes from the screen to the stored result, and somebody can do something new with it. Cutting by part may lead to the same code, but you find out late that it's wrong.
3. **Make the first piece thin and real** (a skeletal subset). It touches what everything else depends on, handles one ordinary case and does a real job. Leave the special cases out. Don't polish it, because later pieces will change it.
4. **Narrow a piece in width, not in depth.** Cut one thing at a time: who uses it, which cases, which channel, which place, which extras. Keep the real outside systems in the path.
5. **Stay between two limits on size, and let the owner choose inside them.** Too big: nobody can check it as one complete change. Too thin: nobody could do a real job with it. Inside a big piece, build the riskiest join first, so that a wrong guess still shows early.
6. **Put the biggest risk into the first pieces, as long as the answer can still change the plan.** If everything is already decided, an early test buys nothing. Mix in what the owner needs most. Risk isn't only technical. Perhaps nobody will want to use it. When the easy pieces go first, progress looks good while the danger waits.
7. **Let a piece wait only for a result that it can't be finished without.** Test each wait with the table below.
8. **Keep work on the same rule or the same files in one piece, or put the pieces one after the other.** The agents share one folder. Two open drafts of the same rule won't fit together. The same part alone is no clash.
9. **Plan the next pieces in detail, and leave the later ones rough.** The first ones show how fast the work really goes.

Example, a parcel service. Cut by part: tables, price rules, screens, then the address service. After three tickets nobody can send a parcel, and the riskiest join is still untried. Cut as slices: a clerk sends one standard parcel inside the country, with the real address service. Then changes and cancellations. Then large parcels. Then customers do it online.

What really has to wait:

| What you see | Does it wait? |
| --- | --- |
| A piece needs a result that another piece makes | Yes. Name the result, who makes it and how you'll know that it's good |
| A piece needs an outside answer, account or approval | Yes. Write it down as work with a name on it, not as a few spare days. Get a date, and try out what you're given |
| One part calls another when it runs | Not by itself. Agree on the interface and on what happens when it fails, and go on |
| Two pieces need the same checker or test system | No. They compete for it. Put them in order, or find a second one |
| Somebody should comment | Only if you need their approval. Otherwise ask, and go on |
| Somebody wants to know the result | No. Tell them |

Try to remove a wait before you plan around it:
- Give one developer the whole path.
- Let one part decide the rule, and let the others ask it.
- Make the interface stable, and test it from both sides.
- Make the scarce thing available on demand, such as a test system that anybody can run.
- Then watch the next similar piece. If it needs the same help at the same point, the wait is still there.

When a piece gives nobody anything new, say what it is, and don't report it as a result:
- **A probe** (a spike) answers one question. Write down beforehand which answer would change the plan. It ends with the answer, or at its limit.
- **A stand-in** (a stub) replaces a real system for a while. It proves your side only. The check with the real system stays on the list.
- **Enabling work** prepares a later piece, such as moving old data.
- **Part of a result that is only safe as a whole.** A shop can't sell gift cards that no checkout accepts. Plan steps that each end in an answer, and release them together.
- **One service's share of a result.** Services are released on their own. So a feature that crosses services becomes one piece for each service, built against the agreed contract, and one that joins them on the real path, as early as it can. The last one switches the result on (`cache/deployment/microservices.md`).

How to run it with this team
- **Plan.**
  1. Walk one real case through the design, from the first click to the stored result. At each design entry, ask what it needs from the one before, and what happens with missing, old or repeated input. Then follow one failure backward. This shows waits and risks that a drawing of the parts leaves out.
  2. For each risk, write why it matters and which piece shows it first.
  3. Cut the pieces, order them, and find the longest chain of waits. Only that chain sets the end. Check that it doesn't need the same role in two places at once.
  4. Make a map. For each piece it says who can do what afterward, what it waits for and when it reaches real users. The map is a forecast, not a promise.
- **Get ready.** The ticket names the result in one sentence, the example that checks it, who says that it's finished, the design entries it touches and what it waits for.
- **Replan.** After each piece, put the top of the list in order again. Which goal comes first is the owner's to decide. If they wish for another order, show which risk it leaves open. Keep features, redesign and open problems on the same list.

What changes for the other roles
- Architect: says which rules have to hold from the first piece on. A piece may leave out cases. It may not leave out the protection for what it does offer.
- Developer: gets one path through several parts, instead of one part.
- Design engineer: writes one patch that covers every part on that path.

Watch for
- "Ticket 1: the database."
- An arrow from every ticket to the one before. It holds up work that could run at the same time.
- The real outside system planned for last, or a piece called finished after a check with a stand-in.
- People who redo by hand what the piece was supposed to do. An agreed manual step is fine. Redoing the work means that the piece doesn't do what it claims.

Done when
- You can say "After this, ... can ..." for each piece, or it's marked as a probe, a stand-in, enabling work or part of a whole.
- The first result goes through every part on its path, with the real outside system.
- The piece that shows the biggest risk is among the first.
- The owner has seen the order, and agreed to the size.

Then open
- `subjects/keep_work_flowing.md` next, to hand the pieces out.
- `cache/risk_first/iterative_incremental.md` when the whole plan should grow in rounds.
- `cache/risk_first/spiral.md` when one risk could end the whole effort.
- `cache/code/vertical_slices.md` when the code itself is organized by slices.
- `cache/teams/cross_team_coordination.md` when another team owns a part of the path.
