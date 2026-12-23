# Which one fits: how much process for a live service?

Purpose
- Find the smallest way of running it in which no case gets lost, before anybody sets up a board, a form or a method.

Use it when
- Somebody asks "Do we need ITIL for this? Or any process at all?"
- The owner names FitSM, COBIT or SIAM
- Something went wrong, and now somebody wants a board, a form or a tool
- Somebody new has to act or agree: a second team, an outside operator, or a supplier with hours of its own
- The records are kept, and nobody decides anything with them

You don't need this page when one person answers for the service, nothing keeps going wrong, and somebody else could finish a case tomorrow. Stay with the service ticket.

The project manager asks, and brings the answer to the owner. The owner decides. The choice goes on the service ticket, with the reason and the day on which you look at it again.

The options
- **The service ticket alone.** This is the plain way, and you have it already: one person who answers for the service, one place where people turn to, rules for changes, a way to recover, a way to reach each supplier, and a look back at what went wrong.
- **One more step, where something was missed.** A second pair of eyes, somebody who can stand in, or a time by which a case has to be taken. It needs no method.
- **A few practices from ITIL 4.** A practice is an ability that somebody answers for, such as Supplier Management. You take the ones that your cases need.
- **SRE (site reliability engineering).** You measure what people get, and set a goal for it. Once the goal is missed, a rule holds back risky versions.
- **FitSM.** A light family of standards, free to download. FitSM-1 holds the requirements. The others hold the words, suggested activities and roles. It's for several departments or companies that have to work the same way, in a scope that you name.
- **COBIT.** It says who decides about information and technology: those at the top, or the managers. It doesn't run a service. With a single owner, that's already settled.
- **SIAM (service integration and management).** Somebody does nothing but join the work of several suppliers into one service. It's for suppliers that have to work with each other, when none of them brings it together.

Ask first

Don't begin with the methods. Take the last few cases that went badly, and follow each one from the first report to the person who got help. The answers come from there.

| Ask | If the answer is | It points to |
| --- | --- | --- |
| Which decision keeps going wrong? | None. It's a worry, or a habit from another company | The service ticket alone |
| | Whether a new version may go out while people can't finish their task | SRE |
| | Who takes a case. People get sent from one to the next | ITIL 4. FitSM, when several companies need the same rules |
| | Which of several services gets the money, or may take the risk | A board, as in COBIT |
| Where did the time go between the first report and a result that helped? | Finding out who may take it, although the right one was there | ITIL 4: who has to take it, by when, and who tells the customer |
| | Nowhere. Everybody took over in time, and the same failure is back at every busy hour | SRE |
| | Waiting for a slow supplier | No method. Try out a way around that supplier |
| | Waiting in line. There was too much for those who were there | No method. More help, or a smaller promise |
| Could somebody else finish a case tomorrow? | Yes | The service ticket is still enough |
| | No. Only one of us knows how it's done | No method. Write it down in "Running It", and let somebody else try it |
| | They'd know how, but they can't get in, or may not do it | One step: the access, and a line in `live_system.md` |
| What can you see of a failure? | Each case that was due, and whether it came in time | A measured goal can work |
| | Only how many are waiting, or one run each night | First a deadline, and a check of the result. A percentage would steer nothing yet |
| Who may hold a release back when the goal is missed? | Somebody who will do it, and the owner backs them | SRE can work |
| | Nobody | Settle that first. Until then, measuring only describes the failure |
| Who takes over when a case leaves the team? | Suppliers, shifts or companies, each with hours of its own | Write down how a case gets to them, who accepts it, and what happens when nobody does. FitSM, when all of them need one set of rules |
| Does somebody outside want proof? | Yes | Read what exactly they ask for, and open `cache/promises/which_one_fits_certification.md` |

Where each one works best

| | Works best when | Doesn't work when |
| --- | --- | --- |
| The service ticket alone | One team sees the whole service and can act on it, not much changes, and people can live with the hours in which somebody answers | Somebody is away or it gets busy, and nobody finds the instruction, takes the case or follows it up |
| A few practices from ITIL 4 | Customers, support, suppliers and developers have to work as one, and several kinds of decisions keep coming back | The trouble is one shaky part that the team owns. Or nobody has time to look after a practice |
| SRE | New versions go out often, there are enough similar cases to count, and the team can change what it runs | A case is rare and grave, so each one needs its own check. Or it must never happen at all, such as a leak. Or the count leaves people out |
| FitSM | Cases keep getting lost between departments or companies, or a contract asks for it | One team carries every duty and can show it. Then the same result takes more hours |
| COBIT | Several services share a budget or a risk, and nobody may say which one goes first | One owner decides |
| SIAM | You deal with each supplier yourself, and that keeps failing | There are a few suppliers, and the team joins their work. Or the new party can't decide anything either |

**When one step is missing,** look at the step, and not at the number of people. Even a large company can hang on one specialist. A step earns its place when it changes what somebody knows, who can act in time, or who agrees to a risk.

| The step | It earns its place when | It only costs time when |
| --- | --- | --- |
| Somebody else checks before it goes out | It can't be undone, or a rule from outside wants a second person | It's small, one person owns it, and going back has been tried |
| Somebody can stand in | A case can't wait until the one person is back | They have no access, may not decide, or are busy with the same incident |
| One list of the versions that belong together | Parts go live at different times, or old work still waits in a queue after a release | Everything goes out together, and no old work is left |
| Others agree first | They have to change something too, or their part reads what yours writes | The change stays inside your part. Then everybody waits, and releases get bigger |
| A board that meets | Several places or teams change the same service, and surprise each other | What is missing is somebody who can act at that hour |

What each one costs

| | To begin | To keep up | How it goes wrong |
| --- | --- | --- | --- |
| The service ticket alone | Little | Little, and it hangs on the few who can act | It works until one of them is away. A slow decline is easy to miss |
| One more step | A name and a time | Each case waits a little longer | Three names on paper, and the same two people behind them |
| A few practices from ITIL 4 | A few pages and habits. Tools, training and boards cost much more | Somebody for each practice, and pages that stay true | Every form is filled in, and people still wait |
| SRE | Measuring, alarms, and a rule that the owner backs | Time from developers, and somebody who answers the alarm | An exact number that counts the wrong cases |
| FitSM | A plan, and a definition for each of its 14 processes | The records and reviews, all year | One change is approved twice, under two names |

What a board as in COBIT costs is in `cache/promises/which_one_fits_certification.md`.

What combines, and what clashes
- **ITIL 4 and SRE work as layers.** ITIL names who sees to the customer's call, the supplier and the change. SRE shows whether people got what they were promised. Set the measured goal tighter than the promise, so that the team acts before the promise breaks.
- **FitSM can use both.** When one action serves two methods, it still gets one record.
- **Two rules for the same decision clash.** Say which one sets the pace for ordinary changes, and keep the other for exceptions. For example, a standing yes for small releases counts only as long as the goal is met. A goal that is met never replaces the owner's yes.
- **Two clocks can both be right.** The supplier answered within its half hour, and your customers still waited. Hold the supplier to its promise, and yourselves to what the customer got.
- **No method adds a person.** It counts only in the hours in which somebody skilled may act. An agent whose session can end isn't cover.
- **Claim only what you really do.** A team that uses some of FitSM's requirements names those, and the service that they cover.

What would change the answer

No method is proven to work better for a small team, so don't promise the owner that. Let your own cases decide. Compare the same kind of cases before and after, with the same people, hours and safeguards. Count how long it takes until somebody takes a case, how many never got an answer, how many ended well, and the hours spent on coordinating. Say beforehand which result would turn your recommendation around.

- **To ITIL 4:** cases are passed on, and nobody accepts them or tells the customer.
- **To SRE:** the same loss comes back, and new versions make it worse. First compare your count with a second one, such as the orders that came in. And see whether somebody really holds a release back.
- **To FitSM:** more companies, shifts or contracts come in, and they disagree about who owed what.
- **Back to the plain way:** the same cases end just as well with less work. Before you drop a step, see that what it protected is still protected.
- **To none of them:** nobody can act in the hours that were promised. Pay for help, or promise less.

Then open
- `subjects/look_after_a_live_service.md`: the plain way, and the test whether somebody else could take over
- `cache/running/itil.md`: a few practices, or an owner who names ITIL
- `cache/running/sre.md`: a measured goal, and the rule behind it
- `cache/promises/which_one_fits_certification.md`: somebody wants proof, or leaders have to share out money and risks
- `cache/running/which_one_fits_who_looks_after_it.md`: nobody is there to act
- `cache/practices/which_one_fits_approving_changes.md`: only the yes to changes is in question
- `cache/incidents/problem_management.md`: the same failure comes back
- `cache/promises/suppliers.md`: it's about one supplier
- `working/put_a_decision_to_the_owner.md`: to bring it to the owner
- FitSM, COBIT and SIAM have no skill of their own. Work from their texts.
