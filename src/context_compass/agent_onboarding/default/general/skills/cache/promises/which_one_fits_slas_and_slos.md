# Which one fits: an SLA, an SLO, both, or a check of each case?

Purpose
- Decide whether to promise a number to a customer, keep one of your own, do both, or look at each case, and what follows a miss.

Use it when
- A customer wants a number in writing: "Up 99.9% of the time. Can we sign that?"
- "We've had three bad weeks. Do we still release on Thursday?"
- People are about to depend on the software, and nobody has said what they may expect.
- There is a number, and nobody can say what happens when it's missed.

## The options

- **Check each case** (the plain way). Somebody looks at each result that matters, and has a fallback when it's wrong. There is no percentage.
- **An agreement with the customer** (service level agreement, SLA). It says what counts, how much of it will be good, who reports it, and what follows a miss.
- **A target of your own** (service level objective, SLO), with a rule. What the target allows to fail is the error budget: 99% of 4,000 orders allows 40 bad ones. The rule says what happens when they're used up, such as "risky changes wait, and repairs go first".
- **Both.** The agreement settles what the customer gets after a miss. A stricter target of your own makes the team act before that.

What follows a miss tells them apart, and not the name. If nothing was agreed with the customer about a miss, it's an SLO, whatever people call it. If nothing follows at all, it's decoration.

## Ask first

| Question | What the answer points to |
| --- | --- |
| Which decision is waiting for the number? | A customer wants a promise, and a way to question the report: an SLA. The team keeps releasing while something gets worse, and nobody outside has asked: an SLO. None: check each case |
| How many cases are there? | One a night, or a few a week: check each case. A single failure would use up everything that the target allows, and a good month doesn't tell you whether this morning's list is right. A thousand or more a month: a share can carry a verdict |
| May it go wrong now and then? | Never, such as charging twice, or showing somebody else's address: it's a rule. Check it every time, beside whatever else you choose |
| Do we know what we can keep? | No, because nobody has measured it, or read what the suppliers promise: no number yet. Agree on the hours of help, whom to turn to, a weekly report of what can be shown, and a day for looking again |
| Do we see a case that was due and got lost? | No, because the records begin in the middle, such as with what was sent: check each case until that is fixed. Such a number looks best on the worst day |
| Who acts when the number is bad, in the hours that we promise? | Nobody: change the hours, the alarm or the scope first. A stricter number doesn't put anybody there. It takes a person, because an agent is only there while its session is open |
| Who may hold a release, and who ends the hold? | Nobody: no SLO yet. The error budget would be just another number |
| Who reads the report, and decides something with it? | Nobody: no agreement yet. Start with one measure that the customer cares about |

## Where each one works best

| Option | It works best when | It doesn't when |
| --- | --- | --- |
| **Check each case** | A few results matter a lot, such as the price list that has to be right before the shop opens. Each one has somebody who sees to it, and nobody outside needs a promise | Small misses keep coming back, and nobody sees them together. Or the only check is "the job ended without an error". Look at the list that people will use |
| **SLA** | Somebody depends on the service, and has to be able to hold you to something. That can be right for a very small service too | A supplier behind it promises less, and nobody has settled that gap. Or the software still changes every week. Then measure, and promise nothing yet |
| **SLO with a rule** | Repairs and new features compete again and again, there are enough cases to count, and somebody can hold a release | Nobody has time to react, the measure misses part of the way to the user, or nobody will really hold a release |
| **Both** | The customer needs something to hold on to, and the team needs to know earlier | The team can't even keep the customer's number. Or both reports always lead to the same decision. Then one is enough |

A small team often needs no more than this: one good measure close to the user, a fallback for the supplier that matters most, and one person who answers for the service. Everything beyond that needs a reason.

## What each one costs

| | Check each case | SLA | SLO with a rule | Both |
| --- | --- | --- | --- | --- |
| **To start** | The least | Talks with the customer, and reading what the suppliers promise. The go-live can wait for it | A measure from the user's side, and a rule that the owner agrees to | Both |
| **To keep going** | Somebody's time for each case. It grows with the number of cases | A report, disputes, and a new version for each change | Somebody who looks, and who holds a release when the rule says so | One set of records, but only when both count the same cases |
| **After a miss** | That case gets put right | What was agreed: a review, a plan or money back | Risky changes wait, and repairs go first | Both, each by its own rule |
| **What it doesn't see** | Small misses that add up | What the clause doesn't count | What nobody recorded | What neither one counts |
| **Speed of change** | Nothing is held up | A strict promise can make a team afraid of every change | A good month lets changes go ahead. A bad one holds them | The hold can come while the customer still has a good month |

## What combines, and what clashes

- **Your own target is an earlier warning only when it counts the same cases.** Even then, a window of 28 days that moves forward every day can disagree with the customer's calendar month. Put both definitions side by side before you call one of them stricter.
- **The two can give different answers, and both be right.** 5,000 confirmations were due. 30 were late, and for 15 nobody knows yet. The customer was promised 99%, so 50 may fail: kept in any case. Your own target is 99.3%, so 35 may fail: nobody can tell yet. The customer gets a good report, and the risky change waits until the 15 are settled.
- **A miss stays a miss.** The moving window gets better by itself when the bad day drops out of it. The customer still gets what was agreed for that month. And a better window doesn't prove that a repair worked.
- **"Never" stands beside every option.** No target pays for such a case.
- **An SLO can't save an SLA that asks too much.** That takes a change in the design, the suppliers, the hours or the scope.
- **Money and learning clash.** With money on a miss, both sides argue about what counts. Inside one organization, a review without a penalty avoids most of that.
- **A supplier's number isn't yours.** Theirs may count answers from their server. Yours counts what reached the customer. Don't pass theirs on, and don't subtract one from the other.
- **A good number doesn't help the people who were hit.** Each of them still needs somebody who sees to it.

## What would change the answer

- **From checking each case to an SLO:** misses come back, and they only show after complaints. The cases can be counted, and somebody has room to keep the rule. Go on checking the few results that matter most.
- **From an SLO to both:** a customer now wants proof, and something that follows a miss. First check that you both mean the same thing. "Sent" and "arrived" need different proof, even at the same percentage.
- **From a number back to a direct check:** a few cases use up the allowance every time, one group of users fails while the total looks good, or cases get lost before anybody counts them.
- **To another number:** it takes heroics to keep it, or it's kept and people stay unhappy. Look at what it measures before you look at the percentage. The change counts from now on, and never for a month that is over.
- **To less:** only the builders use the software, or nobody reads the report.

## Then open

- `cache/promises/service_levels.md` for an SLA, an SLO or both. The architect's version finds the number, and the project manager's version agrees on it and reports.
- `subjects/goals_that_can_be_checked.md` for the measure itself.
- `subjects/rules_that_must_never_break.md` for a "never".
- `cache/promises/suppliers.md` when the promise rests on another company.
- `cache/running/monitoring.md` for a check that tells a person when a case goes wrong.
- `subjects/keep_work_flowing.md` for the rule that puts repairs first.
- `cache/running/sre.md` when the owner wants an error budget that can hold a feature.
