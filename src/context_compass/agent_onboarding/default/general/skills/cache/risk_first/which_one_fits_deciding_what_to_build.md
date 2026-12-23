# Which one fits: When should a team test what to build, and when should it fix requirements up front?

Purpose
- Helps you decide, for each open choice, whether to test it first, agree on it and build, or keep what you have.

Use it when
- Someone asks for a feature, and nobody has shown that it would solve the problem.
- People agree on the feature, and disagree about what it should improve.
- The owner is about to commit money, staff or a date, and the belief behind it was never checked.
- The team keeps researching something that a contract, a policy or an earlier decision has already settled.
- A finished feature passes its checks, and people still can't do what they need.

The options
- **The plain way:** give the current way of working its best fair form, or agree on a short scope and watch one acceptance check.
- **Lean product discovery:** keep an important product decision open, spend the least that can test its riskiest assumption, and let what people do decide whether to go on, change the scope or stop.
- **Requirements fixed up front:** agree on what must be delivered, how it gets accepted and which dependencies are fixed before most of the building starts. This agreement is the baseline, and changing a promise is a decision against it.

Ask first
- Decide for each open choice, not once for the whole project. A fixed result can go with an open way of reaching it.
- `dev_cycle` in the config says how the work is run, not what is worth building. A test fits into every cycle, and into the plain list too. Only a whole plan in phases needs a setting that allows `waterfall`.
- **What should be different for people, and who has to rely on that?**
  - They agree on the result, and examples cover the exceptions: fix a small baseline, with an acceptance check for each promise. Decide separately whether an uncertain detail needs a rehearsal.
  - They name a feature, and disagree about what it would improve: test. Watch the work, and try out one explanation before anybody pays for the feature.
- **What do people do today to get this result?**
  - It meets the need within normal staff time, or would with clearer words: the plain way. Build nothing more.
  - It works, but it keeps taking staff away from other work: test one small change that could remove that burden.
  - It breaks a promise that was already made, and you can repeat the failure: agree on the exact correction. Check the failing case and the normal case. Don't research it.
- **Which choices are still ours?**
  - A supplier, a contract or a policy fixes the rule, the data or the timing: baseline that obligation. Test only the allowed ways to meet it.
  - The owner would stop, shrink or change the build after a certain result: test. Write down that result, and what follows from it, before you start.
- **Which assumption would waste the most if it were false?** Name the kind of doubt: do people want it, can they do it, can it work, or can we keep it going? A test that settles one leaves the others open.
  - People may not understand it, trust it or act on it: look at real recent cases, or test a task with the people it's for. Write down failed tries, and every time that somebody helped.
  - The system may not be able to keep the promise: try out that rule technically, before anybody promises something that rests on it.
- **Can a useful result arrive before the commitment?**
  - Yes, in an allowed setting, with the right people: test, and let the result set the scope or stop the work.
  - No, or there would be too few cases: run a smaller check of whether people understand it or whether it can work. Commit only to what is necessary and supported, and keep the doubt visible.
- **Can the result be counted honestly?**
  - Each case has one defined outcome, and a missing one can be traced: a stronger side-by-side test is possible. Set the group, the period and the limits on harm before you look.
  - Repeated tries count twice, only people who finished count, or the group with the worst experience drops out: repair the counting before anybody decides about money.
- **If it disappoints, who can change it, and at what cost?**
  - Undoing it is cheap and local: a small trial or a small agreed delivery. Either one can be enough to learn from.
  - Others have committed to it, or it's hard to undo for the people it affects: decide the promise, and who may change it. Test the expensive doubts before the promise is made.

Where each one works best
- **The plain way** works best when the current way does the job after a small repair, or when the route is known and the change is small.
  - It also wins a tie. When the new way only reaches the same result, keep the one that takes less work.
  - It isn't enough when the same failure keeps coming back, or when the current way lives on staff time that is needed elsewhere.
- **Lean product discovery** works best when the need, the way people work, their interest or the cost of running it is uncertain, and another answer could cancel or redirect a large build.
  - It also fits when places, devices, languages or groups of users differ, and each may need something else.
  - It needs an observation that arrives in time, somebody who can reach the users, and an owner who can act on a disappointing result. When one is missing, make the smallest commitment that you can support, and keep the doubt visible.
  - It doesn't fit a known obligation. More research only delays it.
  - It never excuses harm. A live trial that lets a forbidden state through is unacceptable, even when the main number gets better.
- **Requirements fixed up front** work best when the people who depend on the result agree on the behavior and on how it gets accepted, and only building and checking are still open.
  - They also fit when a supplier, a contract or a policy fixes the result, when several teams plan around the same terms, or when a late change is costly for people who rely on the promise.
  - They don't fit when nobody has shown that the solution is useful. Clear acceptance can deliver the wrong thing perfectly.
  - They don't fit when the riskiest assumption can't be tried early, or when people need something usable soon.
  - Fix the behavior that is needed, not somebody's favorite way to build it.
  - Fixing them doesn't mean waiting until the end. Try the riskiest part early, let users look at it, and keep a clear way to change a promise.

What each one costs

| | Testing first | Requirements fixed up front |
| --- | --- | --- |
| Work | Finding people, watching them and reading the results takes the same scarce time as building | A change to the agreement has a visible price. When an assumption falls late, several groups redo their work |
| Time | A quick test pays when it avoids a build. A long one without a decision date holds up a known need | Building starts at once when the obligation is settled. Learning at the end that people can't use it moves the real finish |
| Upkeep | It can save a feature and its upkeep. Trial code and switches need a removal date or an owner | Later developers see the reason for each rule. A wrong early premise is hard to pull out once code and outside agreements rest on it |
| Proof | It can show a missing case early. The joined service is still untested | Every promise has its check. The checks defend an outdated requirement just as faithfully |
| Speed and load | It can show that a delay defeats the purpose. The load of a trial isn't the real load | You can agree on a load and test it. Early numbers still have to be checked on the real system |
| Growth | You take in new places step by step. The same easy-to-reach people hide what others need | Teams can plan for known places together. They also share every wrong assumption |
| Security and privacy | Made-up data keeps early learning safe. Every live trial adds data to protect | Access, logging and allowed data can be agreed before the design. The real system still has to be checked |
| Confidence | It stays easy to change direction. Small or hand-picked groups leave doubt | People know what they can rely on. A change takes more work when others depend on it |

- The plain way costs the least to start. Its price is staff time, week after week. Count that too.

What combines, and what clashes
- **Fix what has to hold, and learn about the rest.** A shop can fix that nobody pays twice, and test the words on the payment page.
- **Both go with iterations and increments.** An iteration goes over the work again. An increment adds something that people can use.
- **Keep four facts apart.** The requirement was changed, a rehearsal passed, the joined feature works, and people are better off. Each one needs its own proof.
- **Clash: a live trial that varies a promise.** When a requirement guarantees something to certain people, whoever owns that promise decides first. Only then can a trial change it.
- **Clash: money that is committed to one design, whatever the result.** The question of whether to build is closed. Say which smaller question is still open, such as how people use it, or get permission to reconsider.
- **Clash: a good result or a signature used to excuse a broken rule.** When a rule that must never break is broken, hold any further use on every route, repair it, and check the cases that were hit.

What would change the answer
- **From testing to a baseline:** the evidence has settled the choice well enough for the size of the commitment, or an agreement now fixes the behavior. Write down which evidence that is, and what is still unproven.
- **From a baseline to testing:** people behave differently than assumed, a needed situation was left out, the supplier or the policy changed, or the solution passes its checks and fails in real use. Take the evidence to the owner of the promise. Reopen only the part that matters.
- **Toward less testing:** a simpler way already works, no useful evidence can arrive in time, or every result would lead to the same choice.
- **Toward more testing:** so far people only succeeded in a rehearsal, with help, and the next decision commits real staff time, a supplier or many more users.
- **Keep the agreement, and learn inside it:** the obligations, the safeguards and the deadline are stable, while the words, the order or the technical way are still open.

Then open
- `cache/risk_first/lean_discovery.md`: to plan, run and close a test before building. The project manager has it.
- `cache/phased/waterfall.md`: to fix requirements, and to control changes to them.
- `cache/phased/which_one_fits_regulated_or_fixed_scope_delivery.md`: the requirements are settled, and a date, an approval or the switch to the new system is fixed.
- `cache/risk_first/which_one_fits_large_uncertain_efforts.md`: the problem is clear, and the question is which risk or which usable piece comes first.
- `cache/people/which_one_fits_discovering_user_needs.md`: you have to choose a way to find out what people need.
- The plain way needs no other skill.
