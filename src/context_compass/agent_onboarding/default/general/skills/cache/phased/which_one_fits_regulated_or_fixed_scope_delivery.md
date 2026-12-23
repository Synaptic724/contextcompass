# Which one fits: How should a team deliver when scope or acceptance is fixed?

Purpose
- Pick the lightest way to deliver that keeps the outside commitment and still produces the evidence it needs.

Use it when
- Someone outside the team holds the work to a fixed scope, a fixed date, or an approval before use.
- The `dev_cycle` setting is `open` or `choose`, and a contract, a regulator, a sponsor or a supplier is part of the work.
- The setting is `locked`, the cycle seems to fit badly, and you need the reason before you say so.
- The release depends on a decision that can only be made in someone else's time slot.

The options
- **Short plan** (the plain way): one page with the agreed scope, one early check of the costliest assumption, and one named decision on the tested build.
- **Waterfall:** agree on the scope and the interfaces early, order the work by its dependencies, and change what was agreed only through a recorded decision.
- **V-model:** the same kind of plan, and every decision gets its check when it's made: for the parts, the joins, the whole system and real use.
- **Iterations with a gate:** build, join and check one usable piece after another, learn from each, and hold the release until the required approval is there.
- **Hybrid:** an outer plan protects the commitments that others rely on, and short adaptive work inside it settles the rest.

A **baseline** is the agreed text of a commitment: which version, who agreed, and who may change it. A **gate** is a decision by a named person, against criteria written beforehand, on whether work, money or release may go on.

This holds for all five:
- Four facts stay apart: the build works, someone accepted it, someone allowed the release, and people can use it. A yes to one says nothing about the next.
- Check the costliest assumption first. When it fails, go back to the design, in a waterfall too. Promise a date after that check, not before.
- People decide about gates, acceptance and changed commitments. An agent can prepare the decision. Its review of its own work is never the independent one.
- Choose for each piece of work, not for the whole product.

Ask first

A fixed scope, a fixed date and a required approval bind different decisions. Find out which of them is real.

| Question | If the answer is | It points to |
| --- | --- | --- |
| What exactly is fixed, and who can change it? | Functions, interfaces and a date that a buyer or a supplier already acts on | Waterfall, with a baseline. Also settle who decides a change of scope, and what that does to the release |
| | Only an approval before use. The team may change the design | Iterations with a gate. The short plan for a small, known change |
| | A cutover, a funding decision or a supplier's slot. How people will use the result is still open | Hybrid |
| | "It's regulated" or "it's sensitive", and nobody can name the rule, the contract or the person | Nothing yet. Ask for the text or the person. Sensitive data calls for protection and evidence. Only a named obligation prescribes how the work is run |
| What must the approver be able to follow, from a promise to its proof? | One clear outcome and a few safeguards, on one build | Short plan |
| | Separate proof for the parts, the joins and the whole system | V-model pairs, inside a plan or inside iterations |
| What could still make the date or the need wrong? | A supplier can't show its interface, or two parts may behave differently once they're joined | Any option, but test that join first. Until then, wait with everything that's hard to undo |
| | People can't say what they need until they try it | Iterations with a gate. Hybrid when outside commitments need planning too |
| | What people learn can change the promised outcome itself | None of these yet. First settle what to build |
| What can people try early, without the risk of a full release? | A working piece in a controlled setting, and it can change the next decision | Iterations with a gate |
| | Nothing. The claim depends on the whole system under real conditions | Any option, with the system check agreed in advance. Hold the big claim until it has run. Short cycles gain little here, unless they lower the risk of that one check |
| When can the outside person decide? | Only in an agreed slot | A plan that reserves the slot: waterfall or hybrid. Name the evidence that has to be ready before it |
| | Whenever a build is ready | A gate is enough |
| How often does a small change have to go back outside? | Only when it touches a commitment, and the answer comes in time | A light hybrid works |
| | For every screen, every test and every change of order | It's waterfall, whatever it's called. Plan it that way, or ask to have some of these choices delegated |

Where each one works best

Look for the strongest condition instead of counting them. One outside approval can settle the choice. One missing decision-maker can sink a hybrid.

| Option | Works best when | Not when | How it goes wrong |
| --- | --- | --- | --- |
| Short plan | The change is small and understood, one person can judge the few cases that matter, no other approval is due, and the obligations allow light records | The review crosses several systems, or a supplier's interface was only agreed in conversation | The person who knew the agreement is gone, and nobody can say what was promised |
| Waterfall | The requirements can be checked early, others have to act before the build is ready, and a late change would make them redo committed work | Needs are unknown, change is cheap, something useful is needed soon, or the riskiest assumption can't be tried early | A wrong assumption shows up after the dates and the dependencies are set |
| V-model | Several parts or suppliers have to fit together, a broken join is costly, and the approver wants separate evidence for the parts, the joins and the whole | The need is still being discovered, or requirements change every week and nobody relies on the record | The record goes stale and still looks complete, or it's precise about a need that nobody checked |
| Iterations with a gate | The need or the technique is uncertain, people can safely try a piece before release, and joining the pieces is cheap | The core can't be split, joining is costly, or only one joint trial at the end gives real evidence | Every demo gets called finished, and the whole is never tested |
| Hybrid | One commitment is expensive to reverse, other choices get better with evidence, and that evidence reaches the decision before its window closes | Only one of these is true: take waterfall or iterations. Or nobody answers for the commitment | Two plans disagree, or every small change waits for the same distant approval |

What each one costs

| | Short plan | Waterfall | V-model | Iterations with a gate | Hybrid |
| --- | --- | --- | --- | --- | --- |
| Work for the team | Little, while the scope, the supplier and the person who decides are clear | Planning up front. Much rework when the basics keep changing | Extra checks, and links to keep current. A thicker file without stronger evidence is waste | Joining and checking again and again, and waiting at the gate | Two planning horizons. Waste, when both keep their own record of the same fact |
| Time | Out in the next window, after one check | Protects scarce appointments. One late failure delays the whole package | Bad assumptions show up early. The joined evidence can take the longest | People see pieces soon. The release still waits for the gate | Learning goes on while a slot is reserved. A missed slot rules both plans |
| Later changes | Easy, until a change crosses several parts | One late change runs through several baselines | The links show what a change touches. Old links look like coverage | Small changes stay small. Shared decisions can stay unwritten | Stable commitments, free details. Two plans can disagree about what was approved |
| Testing | A few cases, both accepted and refused | Clear criteria from the start. A flaw at a join shows up late | Checks at every level. A simulation can hide a fault that the code shares | Every joined piece gets checked. Separate demos leave the whole untested | Local checks and whole-system checks. Both have to be about the same build |
| Speed and load | When the change can affect speed, test that path with a realistic load | Agree on the number, and try the riskiest part before the design is fixed | Load checks on the whole, as configured. One part's pass proves little | Check as pieces join, and again when the load assumptions change | Reserve the outside environment early, and compare local results with it later |
| Growth | Fits one change that you control | Shared agreements put the teams in order. Big changes spread slowly | Follows each part through its levels. Review grows with every link kept by hand | Grows piece by piece. Check shared data and capacity before you trust separate results | One common cutover. Different rhythms can give versions that don't fit |
| Security and privacy | Explicit acceptance, and restricted test data | Written safeguards that everybody shares. A late finding can break the design | Every access rule has an expected behavior and a result. It needs checking in operation too | The safeguard has to hold in every piece that people can reach | Mandatory terms are the same everywhere. Two levels with the same vague authority give two answers |
| Confidence at acceptance | Clear, for a narrow change | The baseline and its recorded changes show what to rely on | Each claim can be checked at its level and version | Grows while choices are still open. Accepted pieces aren't an accepted whole | Each decision has its own person and evidence. A vague gate hides who decided |

What combines, and what clashes
- **Fits: V-model pairs inside short iterations.** Keep the version and the result of each check. Run the system checks again when parts change together.
- **Fits: demos beside a gate, as long as they stay apart.** A demo builds evidence. Only the approval allows the release.
- **Fits: one record for both horizons of a hybrid.** It carries the requirement, the exact build, the versions it was joined with, the result and the exceptions. Show a failed or unclear check together with the action it blocks.
- **Control only what others rely on.** A changed return period or a new supplier interface goes to whoever agreed to it, with a look at what else it affects. The wording of a button stays with the team.
- **Clash: every small choice goes to the same outside board.** The adaptive part buys nothing then.
- **Clash: a long specification, iterations in the middle, and the testing at the end.** This is known as water-Scrum-fall. The first real feedback comes after the commitments are spent. To spot it, ask when someone outside the team first sees the thing work.
- **Clash: reordering the work to get around an agreed term.** The order belongs to the team. The term doesn't.
- **Clash: agents that build faster than anyone can check.** Finished work piles up in front of the gate. Start only what can be checked.
- **Clash: a hybrid whose gate makes demands in the middle of an iteration,** or a hybrid with continuous deployment and no feature flags, or with Shape Up when time and scope are both fixed.

What would change the answer
- **Toward waterfall:** similar changes show stable needs and interfaces, and a late change makes a buyer, an operator or a supplier redo committed work.
- **Back to the short plan:** one named decision and a few checks cover everything, and nobody who relies on the result is left out.
- **Add V-model pairs:** checks on the parts keep missing faults in the joined system, or the approver can't tell which promise a result proves. Cut the formality again when one record and the existing tests answer the same questions.
- **Toward iterations with a gate:** people who try it keep changing important requirements before the gate, and the agreement allows that. Think again when only one joint trial gives evidence and the short cycles don't lower its risk.
- **Toward a hybrid:** an outside date, staged funding or a contract keeps deciding which pieces can reach people. Go back to iterations with a gate when the release is the only fixed decision left. Call it waterfall when nobody can name a choice that feedback can still change.
- **The approver, the real environment or the slot is gone:** no option repairs that. Hold the release, or renegotiate the commitment. A passing local test doesn't replace it. An earlier or smaller check helps only when it answers the same obligation.

An example of the last two: a parcel service needs its customs broker to approve a new label before anyone uses it. The label is tested and ready on the 10th. If the broker decides within a day, iterations with a gate are enough. If the broker only decides on the 5th of each month, the same label with the same proof waits until next month. Now a hybrid pays. Reserve the slot, and set the date for the evidence before you promise a launch. The work on the label stays the same. The outer plan protects the next slot. It doesn't turn the missed one into a yes.

Then open
- Short plan: it needs no big skill. `subjects/cut_and_order_the_work.md` is enough (project manager).
- Waterfall: `cache/phased/waterfall.md`
- V-model: `cache/phased/v_model.md`
- Iterations with a gate: `cache/risk_first/iterative_incremental.md` (project manager)
- Hybrid: `cache/phased/hybrid.md`
- The promised outcome itself is still open: `cache/risk_first/which_one_fits_deciding_what_to_build.md`
- Nothing turns out to be fixed from outside: `cache/agile/which_one_fits_one_person_and_several_agents.md`
- Only the release is left to settle: `cache/practices/which_one_fits_release_frequency_and_control.md`
