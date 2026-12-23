# Which one fits: Should a team check architecture conformance in the build or in periodic reviews?

Purpose
- Choose, for each rule in the design, what will show that the code has left it, and how soon.

Use it when
- A design rule has to hold, and you must decide whether a review or an automatic check watches it.
- The same rule keeps breaking, although reviews look for it.
- Every check was green, and an incident still showed a broken boundary.
- A new scheduled job, data writer, configurable handler or outside provider arrives.
- A check keeps blocking work, and nobody believes what it reports.

The options
- **A focused review of the changed boundary** (the plain way). When a change is reviewed, check the one rule that it touches against the code, the configuration or the behavior. Write down the conclusion and what the evidence covered.
- **Conformance checks in the build.** Turn stable, visible rules into repeatable checks: forbidden references, access only through public interfaces, and data ownership where a build test can see it. Decide which findings stop a build.
- **Periodic architecture reviews.** At a release, at a milestone or on a schedule, compare the design with the code, the deployment, the data access and the behavior that was exercised. Settle each finding with whoever owns the rule.

Choose for each rule, not once for the whole project. Three things decide: how much a break hurts, how soon it has to be caught, and which evidence can show it. A build check and a review are often both right, for different rules.

Ask first

| Question | If the answer is | It points to |
| --- | --- | --- |
| 1. Which agreed rule applies, and what would show a break? | A stable rule about references, such as "only through the public interface" | A build check, if the extraction and the map from code to parts see it reliably |
| | Who writes the data, which state, what timing, or a link that is made after deployment | The real writers, the configuration or the behavior. Look at them in a targeted review, or run the real path in a test |
| | Nobody can find an agreed rule | No gate. Keep the difference on record, look up the history, and let whoever owns the design settle it before anything new is permitted |
| 2. How soon must somebody know? | The first wrong write does harm | A gate before release, and a guard at the write itself in the running system. A review covers the rest |
| | The harm grows slowly, and a small change repairs it | A focused or a periodic review. Set the rhythm by how long the risk can be carried |
| 3. Can the relation be extracted the same way every time? | Yes. A known violation fails, and a permitted case passes | Automate that narrow check, and name the rule that it guards |
| | No. Links are chosen at run time, a folder isn't mapped, or several owners share the code | Report the gap. Improve the map, or look at the real configuration or a trace, before you read anything into silence |
| 4. Which entry points and environments count? | One build with its normal routes | Checks on the changes that touch the rule |
| | Schedulers, scripts run by hand, callbacks, several deployments, databases | A release review of the configuration and the effective rights, and tests through the real entry points. Write down the routes that weren't run |
| 5. Is the use required, allowed or forbidden? | Required | Look for its absence, and test separately that it really happens |
| | Allowed | Its absence is harmless. A use that nobody expected still needs an explanation |
| | Forbidden | Look for its presence. A build check fits, if the extraction can see it |
| 6. Does the code break the rule already? | Yes, and it does harm now | Deal with the harm first |
| | Yes, and it can be repaired step by step | List each break by name, and fail on new ones. Remove an entry when it is fixed, so that a return shows |

Where each one works best

| Option | Works best when | Doesn't work when |
| --- | --- | --- |
| Focused review | One small team changes a boundary under a known rule. The code is easy to trace, and a mistake can be fixed before release. The design may still be moving | The broken path lies outside the change. The same mechanical rule comes back every week, and a busy reviewer remembers the feature but forgets the rule |
| Build checks | Several contributors often change a stable boundary, and the forbidden reference can be found the same way every time | The rule is still disputed, or the map is incomplete. A gate on such a rule only makes noise. Report without failing until both have settled |
| Periodic review | The rule is about jobs, data writers, rights, event subscriptions or deployment. Environments load different providers or start different jobs. Names and responsibilities blur although no rule breaks | Harm can ship between two reviews. A review samples, and it comes late |

Match the evidence to the rule. No single kind sees everything.

| The rule is about | What can see it | What stays open |
| --- | --- | --- |
| Which code names which | An import or reference check | Whether the call ever runs, and who writes the data. An event handler can run with no import between the two parts |
| Who may write the data | The effective rights of each role, a search for writes, a trace of the real operation | Whether a permitted writer writes the right thing |
| Which jobs and handlers run | The configuration of the scheduler and of the deployment | What they do when they run |
| A promise that must hold when requests collide | A test through the real entry point, with the real database | The cases that weren't run |

What each one costs

| | Focused review | Build checks | Periodic review |
| --- | --- | --- | --- |
| To start | Almost nothing | The rules, the map, and cases that prove the check | Access to the evidence of a release |
| Each time | A reviewer's attention, spent again on the same mechanical rule | Build time. Large checks with a database slow the feedback | A reviewer's time. It grows with the parts, the environments and the owners |
| To keep up | The rule and the evidence, kept for the next reviewer | The map, the cases and the exceptions change with the design | Findings that span several releases |
| When you hear | At once, if the right reviewer is free | At once, for the rules that it supports | Late. A repair can then touch several owners |
| What it misses | Everything outside the change | Everything outside its extraction, map, settings and tests | Whatever happened between two reviews, and what wasn't sampled |
| In a large system | Reviews across teams get slow and uneven | Rules can be shared, if every part is mapped the same way. Generated code and parts that ship alone need a scope of their own | One pass can cover the riskiest parts of several teams. Let a tool extract the facts |
| How it fails | Different reviewers reach different results | A wrong map or a flaky test blocks unrelated work, and people learn to ignore it | It is trusted alone, and sees the damage afterward |
| For security | Can see a privacy problem that no rule describes | Can catch a forbidden import, and test that a role can't write. Can't show what each deployed identity may do | Can inspect the rights of each role, without exposing secrets, and unusual routes and the logs |

What combines, and what clashes
- **Combine a fast gate with slow evidence.** Put dependency rules in the build. Test a sensitive write through its real path. At each release, compare the deployed rights with the intended ones. Keep a guard in the running system for the paths that the tests missed.
- **Example.** In a shop, only the Stock part may change stock levels. The build forbids every import of Stock's storage code, and it is green. The nightly supplier feed runs under a database role that can write every table. Its code never names Stock, so no import check will ever see it. The scheduler's configuration and the rights of that role show it at once. Give the job a role of its own, and test both sides: it can still write what it owns, and it can't write stock levels. Then look at what it wrote. A permitted writer can still write something wrong.
- **Combine the arrows with the lines behind them.** One arrow between two parts can stand for many references. New code that isn't on the map changes what is covered, and no arrow changes.
- **Combine a late finding with a look at the damage.** When a review finds a route that skipped a rule, close the route first. Then check the records that it touched. Say which log entries are missing. Never add them afterward as if they had been there.
- **Keep known violations and exceptions apart.** A known violation was there already, and nobody approved it. An exception says who permits which departure from which rule, where and until when. Keep both by name. A count hides one that was fixed and another that was added.
- **Clash: a gate on a rule that isn't settled.** People learn to work around it, and stop believing the gates that are right.
- **Clash: a wider rule, made only to turn the build green.** It erases the question that the check raised. Let whoever owns the design change it first. Then change the check.
- **Clash: only a calendar review, for a rule whose first break does harm.** Bring the check forward to the change or the release, and see whether the write needs a guard.

What would change the answer
- **From a focused review to a build check.** The same stable rule keeps coming back. Reviewers miss new breaks, or recheck identical references. First make sure that the map covers the code. Then show that the check fails on a known violation and passes the ordinary path.
- **From a green build to release evidence.** A new scheduler, configurable handler, provider or data writer arrives. Or an incident happens that the green checks didn't predict. Inspect the deployed route and its effects. Extend the build test only if it can really create those conditions.
- **From a periodic review to an immediate control.** Reviews keep finding changes after they did damage. Move the check to the change or the release. If the promise must hold on every write, add a guard at the write as well.
- **From a hard gate to a narrower rule or a report.** Most failures come from a wrong map, from generated references that don't matter, or from a test that never reaches the real operation. Repair the coverage, and show one case that fails and one that passes. Meanwhile protect the promise with a review or a guard in the running system.
- **When new evidence arrives.** A decision changed the scope, an exception ran out, or a fixed violation came back. Judge the finding again, against the design in force and the concrete lines. The latest number of findings shows none of this.

Then open
- For a focused review: `cache/judging/conformance.md`. It has the order in which to judge a finding. The architect, the developer and the design engineer each have a version.
- For checks in the build: `cache/judging/conformance.md` for rules about structure and data ownership. `cache/judging/evolutionary_architecture.md` for other promises that must hold through every change, such as speed, privacy and correct data (architect and developer).
- For a periodic review: `cache/judging/conformance.md` for the whole design, and `subjects/compare_code_with_a_design.md` for one part of it (design engineer). Also `cache/describing/design_models_and_patches.md` when the design itself has to change (architect and design engineer).
