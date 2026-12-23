# Which one fits: Which Extreme Programming practices should the team adopt?

Purpose
- Helps you pick the Extreme Programming (XP) practices that catch the team's real mistakes earlier, and leave out the rest.

Use it when
- The same kind of mistake keeps turning up late: in review, when changes are joined, or when users try the result
- The owner asks which XP practices are worth their cost
- Agents write both the code and its tests, and both carry the same wrong assumption
- Only one developer understands a rule that many changes touch

The options
- **One developer, a quick, focused review and the shared checks** (the plain way): the owner's examples stay, the joined version is tested, and someone qualified looks at the exact change.
- **The short engineering loop:** a failing test first, the smallest change, a tidy-up that keeps the behavior, and small changes that join the shared code often. In XP's words: Test-First Programming, Incremental Design, refactoring and Continuous Integration.
- **Pairing and direct contact where they pay:** two developers work on the same code at the same time while the design is still open, and someone who can settle a disputed example is at hand. Everything else gets an ordinary review.
- **XP as the way of working:** all the practices together, with stories picked every week, small releases, shared ownership, and room for surprises.

The joined version is the change together with everyone else's latest work. Every option checks it, the plain one too. Only the last option changes how the work is planned, so it's a choice for `dev_cycle`. The others fit inside any cycle. Test-first has a setting of its own, `test_driven` under `construction`, and the architect offers that one.

Before you ask, follow the last few real changes from the first example to the release. The practice that pays is the one that would have caught the last costly mistake earlier.

Ask first

| Question | If the answer is | It points to |
| --- | --- | --- |
| Where did the last costly mistake first show up? | In a test of a known rule, after the code was written | Test-first, on the next similar change. Check that the old code fails for the expected reason |
| | When two changes that had each passed were used together | Joining small changes often, and testing the joined version on the path that users take. More isolated tests come second |
| | Nobody had settled the rule | Direct contact: an example from the owner or a user, before anyone writes a test for it |
| Can the owner settle a disputed example before the code depends on it? | Yes, one person may decide, and the users can be reached | Stories and examples, talked through directly. If this comes up every week, the wider way can pay |
| | People are away, or disagree about who decides | Arrange the decision, or make the scope smaller. Hold the disputed part until then |
| What would a second developer add while the code is being written? | Knowledge of another part, a second real caller, or an eye for an expensive design mistake | Pairing, for that decision |
| | Little. The edit is familiar, and a review comes right after it | The plain way does as well |
| Can the work be joined daily, with the review that's required? | Yes, the changes are small and the checks are quick | Short branches and frequent joining. The release decision stays as it is |
| | No, many drafts wait for the only reviewer | Smaller pieces, and a limit set by the review time. Short branches don't empty that queue |
| What can users get from a small release? | One useful path, with all of its protection | Release that path, and watch it in use |
| | Nothing until another part, a supplier or a decision is there | Join early, and hold the release |
| What did agents add to the last few similar stories? | Small drafts that someone could check, test and join | Keep that use |
| | Drafts that disagree, share a mistake or sit unread | Fewer starts, an expected result from outside the draft, and the person who has the missing knowledge |

Where each one works best

| What keeps going wrong | Try first | Add more when |
| --- | --- | --- |
| Nothing much. Examples are agreed, and the review is quick and useful | The plain way. Someone can join for a moment when something is unclear | A second pair of eyes keeps finding the problem only after an expensive design choice or a merge. Then pair |
| The same known rule keeps breaking | One failing test, with an expected result that was agreed apart from the code. In old code, first record what it does now | Small tests miss the real storage or supplier. Then add a wider check. If the tests copy the code's inner steps, test further out |
| Changes pass alone and fail together | Smaller pieces, short branches, frequent joining, and a quick repair of a broken shared version | The quick build can't see a path. Then keep it quick, and run the wider check on the same version |
| The developers understand the code, and keep guessing what the owner means | Examples that can be checked, agreed by the owner, a developer and a user | Such decisions come up all the time. Then plan together regularly. What counts is that somebody there can decide |
| One developer holds a shared rule | Pair on the next hard example, and take turns through real work | The other one makes the next change safely alone. Then it pays, so pair on more of this work. If the two can't meet, one short decision session and a focused review will do |
| Review waits for code from agents | Fewer open changes, an example from a person, and an allowed reviewer on the exact version | The answers arrive in time to help. Then let other agents look into separate questions, without editing |
| Checks, approvals or equipment are fixed from outside | Keep them, and use XP practices for what the team decides itself | An early check with the supplier or the approver can be paid for. A quicker loop inside the team doesn't replace it |

XP as a whole earns its place when wrong assumptions about the product, a drifting design and failures at joining come back together, and the owner and the team can stay in close contact.

Each one has a point where it stops working:
- **The plain way:** the review comes after the interface is chosen, or after three more changes were built on it. It also needs a reviewer who knows enough to see which example is missing.
- **The short loop:** the tests copy the inner structure and block a safe tidy-up. Or they share the code's wrong assumption. Or quick tests never touch the real storage, screen or supplier.
- **Pairing:** the partner is days away, the edit is routine, or both share the same assumption.
- **XP as a whole:** the owner or the team can't give it the time, or one or two practices already answer the need.

When agents write the code:
- Get the expected result from a person before any agent proposes code. Otherwise the same mistake can end up in the code and in its test.
- Watch the test fail on the old code. A setup error is a different failure, and proves nothing about the rule.
- A second agent isn't a human pair or an independent reviewer. Give it the rule and the examples, and a question of its own.

What each one costs

| | The plain way | Short loop | Targeted pairing | XP as a whole |
| --- | --- | --- | --- | --- |
| Time | One builds, one reviews. A late finding means another pass | Building quick checks, and keeping them quick | Two people on one decision. Count their hours apart from the elapsed time | Pairing, contact with the owner and care of the shared build never stop |
| Later changes | Knowledge of a shared rule stays with whoever wrote it | Tests make it safe to change the structure. Tests on inner calls make it harder | A pair can simplify an interface before others depend on it | Everyone can change everything, if the knowledge really spreads |
| Speed of delivery | Quick when the review is quick. The wait for it can be the longest part | The joined result is ready sooner. The release is still a separate step | An early disagreement can save a rewrite. Days of waiting for a partner lose that gain | Useful feedback comes sooner. Outside dates still decide when users get it |
| Where it falls short | Whatever nobody thought of testing | How the parts meet, unless a wider check covers it | Assumptions that both share | A slow build makes work queue, whatever the other practices do |
| Security | A small change is easy to inspect. A big draft isn't | Tests of the access rules, with made-up data, on the joined version | Someone who knows the policy can object early. A required independent approval stays | Every small release carries its full protection |
| Agents' drafts | One small draft gets the usual review | Each draft needs an expected result from outside it, and a failing test before the fix | People decide. Agents get tasks that don't touch the same code | The open work is limited by what people can check |

None of them tests speed under load. Quick tests shorten the developer's wait, not the user's.

What combines, and what clashes
- **Examples from the owner, and test-first:** the example says why the test matters. Test through the real way in when the saved result matters.
- **Pairing, and a required independent review:** you may need both. The pair wrote the change, so neither of them is the independent reviewer.
- **Short branches, and a check of the joined version:** branches alone aren't enough. Two small ones can each pass and fail together.
- **Joining, releasing and switching on** are three separate steps. You can join daily and release weekly. A switch in the code (a feature flag) can hide a part that's already joined. Test it on and off, and plan its removal. Skip it when a small compatible change can be released the normal way.
- **XP practices inside Scrum, Kanban, a bet or a plan with gates:** the other one says what comes next, and XP says how it's built. Saving tests and joining for a last phase clashes with XP. A required outside approval at its own date doesn't.

What would change the answer
- **More test-first:** mistakes keep coming in clear rules that could be tested, and reviewers only notice them after the code is written. Narrow it when the tests grow around inner calls, block a safe tidy-up, and miss the real caller.
- **More pairing:** two people keep finding a serious disagreement before it spreads, or the next developer no longer waits for one specialist. Narrow it to those decisions when it mostly adds waiting, and a quick review shows the same.
- **More effort on joining:** passing alone keeps hiding a wrong joined result. If the joined version is already checked, and the work really waits for an approval or an answer, fix that instead.
- **XP as a whole:** the three kinds of trouble return together, and the people are there for it. When the work turns routine, keep only the practices that still pay.
- **Fewer agents at once:** checked changes wait longer, more of them come back, or examples from a person keep contradicting the generated tests. Allow more only when the checks keep up.

Judge a trial on similar work with the same follow-up time: the time to the first real failure, the time to a checked joined version, the hours with corrections, what's still unfinished, and what users really used. An earlier draft isn't an earlier release, and a faster release isn't a correct result.

Then open
- The plain way: `subjects/testing.md` (architect, developer) for what the shared checks have to show, and `subjects/keep_work_flowing.md` (project manager) when reviews wait
- The short engineering loop: `cache/construction/test_driven.md`, then `cache/practices/ci_cd.md` and `cache/practices/trunk_based.md` (project manager, developer). For the developer, also `cache/principles/refactoring.md`
- Pairing and direct contact: `cache/agile/xp.md`, also for what replaces a pair when agents build
- XP as the way of working: `cache/agile/xp.md`, as the whole cycle
- One person checks the work of several agents: `cache/agile/which_one_fits_one_person_and_several_agents.md`
- Joined and accepted work waits for its release: `cache/practices/which_one_fits_release_frequency_and_control.md`
