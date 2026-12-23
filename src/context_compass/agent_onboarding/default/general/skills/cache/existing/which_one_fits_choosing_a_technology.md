# Which one fits: the tools that you have, the usual ones, or something new?

Purpose
- Choose a language, a framework or a big library so that the team can look after it for years, and can get away from it again.

Use it when
- "Which language do we write this in?" Or which framework, or which library that everything will rest on.
- Somebody wants to bring in something new: "Everybody is moving to it."
- A plan, or finished code, uses a framework or a big library that the design doesn't name.
- What you rest on has a new owner, or hasn't had a release for a year, and somebody asks whether to stay.

You don't need it for a small package inside one part (`cache/practices/secure_development.md`, developer). Whether to build at all is in `cache/existing/which_one_fits_make_buy_or_reuse.md`, and a database has its own page: `cache/storage/which_one_fits_choosing_a_database.md`.

The developer proposes, and the architect decides. A new dependency also takes the owner's yes. The owner hears what it costs, who looks after it, and what is hard to change later.

The options
- **What you have.** The plain way. Nothing to learn, and nothing more to look after.
- **The usual one.** What most teams have taken for this kind of job for years. Its faults are known, and its maker says how long each version gets repairs.
- **The newest.** It promises to do something much better. Nobody knows yet how it fails.
- **One of your own.** The few functions that you really need, written by the team.

Ask first, in this order. The early ones can end the search.

| Ask | If the answer is | It points to |
| --- | --- | --- |
| 1. What is fixed already? | The owner has decided it, this joins code that exists, the platform takes only one language, or the field has all its tools in one | That one. Write one line with the reason, and stop here. Go on only if its own repairs end soon |
| 2. What exactly makes it too hard with what we have? One sentence | Nobody can write that sentence | What you have. Often, somebody just wants to use the new thing |
| | "It works, but it's more effort" | What you have, as long as that costs less than looking after one more thing for years |
| | "It can't keep this goal, and here is the measurement" | Go on |
| 3. Who can repair it when no agent is running? | Somebody on your side | A strong reason for what they know |
| | Nobody | The usual one. There are people who know it |
| 4. How long will the software live, and how long does one version get repairs? | Divide, and round up. Six years are at least three versions with two years each, and at least two with five | Each step to the next version is a piece of work. Put it in the sum |
| 5. Who makes it, and who pays them? | One or two people in their free time | Only where you could be somewhere else within a month |
| | One company | One decision there can change the license or end it. Take it with a written promise about repairs, and know your way out |
| 6. How would we leave? | One part of ours stands in front of it | Choose fast. You can change it later |
| | It calls our code, or our code is written in it | Choose slowly, and try it out first |

Where each one works best

| Option | Works best when | Doesn't when |
| --- | --- | --- |
| What you have | It keeps every goal, also with more effort | A goal fails, and you've measured it. Or its own repairs end soon |
| The usual one | The project has nothing for this yet, and the job is ordinary | It lacks the one thing that this software is for |
| The newest | It's for what makes the software special, nothing older can do it, and you can manage without it for a while | People depend on it at every hour. Or the reason is that it's new |
| One of your own | You need a small part of a big library, or the rules are your own | It's an ordinary hard problem, such as dates or encryption |

How to see whether somebody looks after it
1. **Is it over already?** The page of the package or of the repository says "archived" or "deprecated". An installer doesn't have to tell you.
2. **How many people made half of the changes in the last year?** In a copy of the repository, `git shortlog -sn --no-merges --since="1 year ago" HEAD` lists them. Add up from the top. Leave out bots, and watch for one person with two names. Without `HEAD`, an agent gets an empty answer. In a copy made with `--depth 1`, all but one person are missing. Professionals call the number the contributor absence factor, or bus factor. One or two is common, also in famous projects, and it's still a risk.
3. **Who pays them?** One company, several, a foundation, or nobody? A company changes the license most easily when contributors have to give it the rights to their code. Under a neutral foundation, no company decides alone.
4. **Was there a release within a year, and do reported security holes get repaired?** A small, finished library is the exception. It can go for years without a release.
5. **What does the maker promise?** How long does a version get repairs, and how do they announce what breaks? Some repair only the newest patch, so small updates never stop. A version that starts with 0 can still change everything.
6. **Read the dates on the maker's own page,** and write the day beside them. As of December 2026, Node.js, Angular and Django have just changed their rules. What you remember may be the old one.

These signs mislead:
- **Stars and downloads.** Stars can be bought, and downloads count machines.
- **"Everybody uses it."** One product ran in about half of all cloud native environments, by one company's count, and one or two people looked after it in their free time. In March 2026 the project ended, and since then it repairs nothing, not even security holes. What was installed goes on running, so only those who check find out. And by now, part of "everybody" is agents that take what they have seen most.
- **A total score.** The same number can hide different faults. Ask one question at a time.
- **"It isn't on the technology radar."** A radar shows what moves. What has been settled for years isn't on it.

What an agent's memory does to this choice
- **You propose what you have seen most.** In a test with older models, a well-known library came along in up to 45% of the tasks, although they didn't need it. Write down your first idea, and then look for two others on purpose.
- **You recommend one thing, and your code uses another.** So the design names the choice and its version, and whoever checks the code looks at the imports.
- **Naming the version isn't enough. The documentation of that version helps.** In a test with three libraries, the version alone brought nothing. So the design ticket says where that documentation is.
- **A package name can be made up.** In a test with models of 2024, the better ones made up one name in twenty, and often the same one again. An attacker can take such a name. Start from the project's own site, and not from the name.
- **"Agents write it well" counts, but not first.** It helps most where a type check, a build or a test shows a wrong call at once.

How to try it out, when the answer is still open
1. Take two to four candidates. What you have is one of them.
2. Imagine that it has failed, a year from now. What was the cause? Try that.
3. Before you start, set the end, in days or in AI budget, and write down what would make you say no.
4. Try the exact version that you would use:

| Try | It's out when |
| --- | --- |
| The hardest case, at its real size | It misses a goal that you can't give up |
| Stop it in the middle, and give it something wrong | Nobody can tell from its messages what happened |
| Go from its last main version to this one, with a small example | You change many places by hand, and nothing shows you which |
| A fresh agent builds something small, with that version's documentation | It calls what doesn't exist there, and no check says so |
| Take it out again | You can't say which places would change |

5. The trial brings facts, and the architect decides. Write down versions, settings and steps, so that somebody can repeat it.
6. Throw the code of the trial away. Keep the tests, and run them on each new version.

What each one costs

| | What you have | The usual one | The newest | One of your own |
| --- | --- | --- | --- | --- |
| To learn | Nothing | Some, and it's written down | Much of it from your own mistakes | Nothing for whoever wrote it, all of it for the next one |
| Each year | What you pay already | One more thing to update and to watch | The same, and more that breaks | All the upkeep, security too |
| When it breaks | You know how it fails | Somebody has had that before | You may be the first | You're the only one |
| How agents write it | Well, because your code shows them how | Well | Worse, because they've seen little of it | Only with your code in front of them |

**To leave** depends less on the option than on where it sits:
- **Easy:** a library behind one part of your own, which passes on only what you need and shows none of the library's types.
- **Hard:** a framework. It calls your code, so nothing can stand in front of it. Keep the rules of the business out of it.
- **Hardest:** the language, and everything that others already call.

What combines, and what clashes
- **Everything usual, and one new thing where the software is special.** There, it can pay.
- **The rule of thumb is about three new things, for a whole company and for a long time.** A small team has room for fewer. A new language, a new framework and a new database in one plan have used that up.
- **Clash: two new things in one piece.** When it fails, nobody knows which one did it.
- **Clash: the new one beside the old one, without an end.** If both do the same job, put the move in the plan, with the day on which the old one goes.
- **Clash: the best tool for each part.** Each one is a little better, and somebody has to know, watch and update every one of them.

What would change the answer
- The owner, the license or the promise about repairs changes. Look again that week, and not with the next plan.
- One person now makes half of the changes.
- The version runs out within a year, and the next one is very different.
- The sentence from question 2 isn't true anymore, because what you have can do it now.

Write that sentence down with the choice. Add the candidates, what you tried on which day, and what would reverse it.

An example: parents book lessons at a music school, on a page that the school has had for years. A developer proposes a new framework for live pages, because everybody uses it. What is too hard today? "A lesson that gets free has to show on every open page within ten seconds." The page can ask every five seconds. With 300 parents, that's 60 small requests a second, and a test shows that the server can take them. So nothing new comes in. **Now one fact is different:** three teachers plan on one timetable at the same time, and have to see each other's changes while they type. The trial shows that asking every five seconds loses changes. Of two candidates, the newest is at version 0.9, and one person makes most of its changes. The usual one gets three years of repairs for each version. It wins, for that one page. Everything else stays.

Then open
- `cache/practices/secure_development.md` to bring in a component from outside (developer)
- `cache/risk/licenses_of_free_code.md` for what its license asks of you (project manager, developer)
- `cache/contracts/component_based.md` to write down what you rely on
- `cache/dependencies/which_one_fits_dependencies_inside_an_application.md` to keep your rules out of a framework
- `cache/running/what_runs_out.md` for the day on which its repairs end (project manager, developer)
- `cache/practices/update_a_library.md` for each new version (developer)
- `cache/deployment/which_one_fits_what_runs_it.md` for where it runs, and the sum for each month
- `cache/existing/which_one_fits_rewrite_repair_or_replace.md` to get away from something old
- `subjects/record_a_decision.md` to write it down (architect)
