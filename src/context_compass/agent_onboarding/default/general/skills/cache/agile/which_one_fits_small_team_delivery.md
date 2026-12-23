# Which one fits: Scrum, Kanban or Shape Up for a small delivery team?

Purpose
- Choose how one small team picks its next work, protects its attention and finds out whether the result helped.

Use it when
- A small team with several people in it has to choose how it runs its work, and the `dev_cycle` setting leaves that open.
- The plan keeps breaking in the same place: urgent requests push work aside, finished pieces don't add up, or one project keeps growing.
- The owner names Scrum, Kanban or Shape Up, and you want to check whether a plain list would do.

The options
- **One ordered list, the plain way:** one change at a time, a clear finish condition, a rule for urgent work, and a short regular review.
- **Scrum:** one shared goal for a fixed period of a month or less, called a Sprint. At the end, users look at a usable result, and the team looks at how it worked.
- **Kanban:** every started piece is visible, and the number in progress is limited. A new piece starts only when there is room, which is called pull.
- **Shape Up:** the owner says how much time a problem is worth, called the appetite. Someone shapes a rough solution that fits. The team then gets protected time for it, called a bet. Optional parts can go, and the work stops by default at the cutoff.

Ask first
- Start with the decision that keeps going wrong. That is what the method has to fix.
- Compare the options on the same result, people, release days and quality bar. A checked change, a release and a result that a user saw are three different things. Say which one you mean.
- With `open`, offer what fits, with the plain list beside it. With `choose`, offer only the names in the setting. The plain list may always stand beside them. The name `agile` there stands for Scrum, Kanban, Shape Up and XP. Either way, say which fact would change the answer, and let the owner choose.
- With `locked`, don't compare. Use what the setting names, and say once where it fits badly. With `none`, take the plain list.

| Question | If the answer is | It points to |
| --- | --- | --- |
| What can a user do when the next piece is finished? | Something useful, and pieces seldom overlap | The list |
| | Something useful, but several pieces compete for the same review | Kanban |
| | Nothing yet. Several pieces have to work together, and users should steer often | Scrum |
| | Nothing yet. The problem is understood, and the whole result needs protected time | Shape Up |
| When did urgent work last change the plan, and what did it push aside? | A few real incidents, and someone can cover them | Scrum and Shape Up stay possible. Agree on the exception now |
| | Urgent and planned work keep needing the same people | Kanban, with a written rule for what may jump the queue. If real incidents take everything, find more cover |
| Who can change the order, and how often can users look at real software? | One person with authority, who can bring users to a regular review | Scrum |
| | Someone can order small items as they come, and users can check each one alone | The list or Kanban. Add a regular look at the product when one decision covers several items |
| What must stay, even if the work costs more than expected? | A smaller solution still does the job, with all its checks | Shape Up. The appetite helps you agree on what may go |
| | Every feature and the date are in a contract | None yet. First settle whether it can be done, and who may change it |
| Where did the last few changes wait? | For review, for corrections or for one specialist | Start less, and make the limit visible: Kanban |
| | Finished, but waiting for an outside decision to release | None of the four. Work on that decision |
| Can the builders be left alone while the live service runs? | Yes, someone else is named to cover it | Shape Up. A Sprint Goal works too, if there is room to finish something usable |
| | No, they will keep leaving the planned work | Kanban or the list. Count the interruptions as work |
| Can the owner really stop paying at the cutoff? | Yes. They can turn it down, reshape it or fund it again, based on what was seen | Shape Up |
| | No. Unfinished projects always get more time | Not Shape Up. Change how work gets funded, or aim for a smaller result with an earlier look |

Where each one works best

| Option | It works best when | It doesn't when |
| --- | --- | --- |
| **The list** | Demands seldom overlap, the work is familiar and feedback comes at once. One named person picks the next change | Work starts that isn't on the list. Blocked time goes unnoticed. Nobody looks at the combined product |
| **Scrum** | The work is complex, has one goal, and raises questions that users and team can only settle together. It needs all three: one person with authority who orders the work, a usable result inside every Sprint, and users who come to the review | Live incidents keep beating the goal. Unfinished changes pile up for late testing. One of the three is missing, and a full calendar doesn't make up for it |
| **Kanban** | Requests arrive irregularly, each is useful alone, and there are more of them than anyone can check | Items finish fast, but the user's whole task stays incomplete. Everything is called urgent. Work waits before the start that you count, or after the finish that you count |
| **Shape Up** | A large request has a much smaller valuable answer. Someone can shape it with both domain and technical knowledge. The time can be protected, and a reduced version really solves the problem | The core is still unclear near the end. The problem itself has to be rethought every week. Every cutoff turns into an extension |

- **None of them supplies a missing specialist, an outside answer or an approval.** Kanban shows the wait, a Sprint points attention at what is usable, and shaping can limit or refuse the work. You still need a name and a date for the missing thing.
- **An idle developer or agent is not room for review.** Count drafts, reviews, corrections and blocked pieces as started work.
- Sensitive data or a narrow release window doesn't decide it. All four work with clear access rules, real checks and a separate decision to release.
- When the product grows, start with the smallest unit that the team can build, check and put into use. If work keeps waiting at another team's boundary, show that queue, and test the versions together.

The same request, four ways: a parcel service wants customers to collect at a corner shop. The shop's till has to confirm each pickup, and its supplier answers late.

| Option | What happens next | When the answer is late |
| --- | --- | --- |
| **The list** | Pickup at one shop is the one active outcome. A clerk tries it at the next short review. More shops are a separate item | Keep the draft and wait, or take a route that can be checked. If the wait is short, this is as good as the others |
| **Scrum** | The owner says what a pickup is worth to customers. The whole team writes the goal and builds a slice that can be used | Drop extra wording or layout with the owner, and keep the goal and the checks. If the whole route isn't ready, say so at the review and put the items back on the list |
| **Kanban** | The owner orders the smallest results that can be checked. A second one starts only when there is room to review it | The blocked piece stays inside the limit, and everyone sees it age. Help it along, or finish an independent piece if there is room |
| **Shape Up** | The owner says how much time the pilot is worth. The supplier is asked before the bet. The uncertain part comes first: a parcel that moved after its pickup code was sent | The open question stays marked as unsolved. If the result still needs it at the cutoff, stop. Then decide whether a smaller result deserves new time |

What each one costs

| | The list | Scrum | Kanban | Shape Up |
| --- | --- | --- | --- | --- |
| **Attention** | Little, while few items touch each other. One urgent change can pull everyone in | The time of the person who orders the work, and four events in every Sprint | Upkeep of the rules and the numbers. A limit that is too tight leaves a good reviewer idle | Shaping, review, cover for support, and the pause between cycles |
| **What waits** | Everything behind the one active item | Finished work can ship during the Sprint. The joint look waits for the review | Nothing waits for a period to end. Count the waits before the start, in review and before release separately | Ideas wait for a bet. Usable parts wait too, if they are bundled into one release |
| **What stays unseen** | The combined product, and time spent blocked | Checks that pile up at the end of the Sprint | A whole user task that is still incomplete | The hard part, when the demo shows the easy path |
| **Shared design** | Repairs crowd it out | The goal keeps related changes together. Pressure at the end makes cleanup look optional | Design work that nobody has let in stays invisible behind a busy stream | There is room to simplify connected paths. A rushed cut at the end leaves duplicate rules |
| **Safeguards** | Repeated exceptions go unnoticed without a record | They belong in the written quality bar from the first Sprint on. A deadline never makes unsafe work done | Jumping the queue changes the order, never the checks | Cut optional behavior, never the safeguards |
| **When the live product breaks** | Name who restores it, and note where the interrupted change stands | The developers replan and talk about scope. Constant emergencies make every goal fragile | The rule for urgent work shows what it displaces. If everything is urgent, it protects nothing | Protected time needs real cover. A serious incident can make the cutoff impossible |

None of them makes the software faster, safer or more reliable by itself. That depends on what gets built and tested.

What combines, and what clashes

| Combination | It works when | It clashes when |
| --- | --- | --- |
| Kanban's limit inside a Sprint | The Sprint Goal says which work counts, and the limit says whether it may start now | Everything selected starts on the first day, or every urgent request gets in by itself |
| An appetite before work enters Scrum's list | You ask what an idea is worth, and shape a smaller version, before the owner orders it | A betting decision goes around the owner's order. A six-week cycle is also too long for a Sprint |
| Limits inside a bet | Drafts and reviews are limited, and support work is visible | The protected builders are also on duty. Say so when the protection shrinks |

- Under every option, test the pieces together, review the version that will be released, and look at the live product afterward.
- A review of the product is not an approval to go live. Approval follows its own conditions.

What would change the answer
- **From the list to Kanban:** ready changes regularly wait for the same review, or started work stays unfinished. Go back when starts seldom overlap and the controls no longer change a decision.
- **From Kanban to Scrum:** pieces finish on time, but users keep missing a usable whole. First try a small shared goal and a fixed date for users to look. If that works with pull, stay.
- **From Scrum to Kanban:** urgent work keeps displacing the goal, even with better cover. Or Sprints end with unchecked changes, and the pieces can't get smaller. First make sure that the cause isn't a missing skill, a missing decision or missing evidence for the release.
- **To Shape Up:** earlier projects outgrew what the problem was worth, a smaller shape would do the job, and recent records show protected time for building and for review.
- **Away from Shape Up:** every cutoff becomes an extension, an important dependency is untested when the bet is made, or support needs the same builders. If the core can never fit, put it off or shape a different result.
- **A tie:** two options can be equally good if the team already does what they ask for. Make the smallest change that fixes the real problem.
- **To see which way it goes,** watch four things for the same kind of result: the wait before the start, the wait in review, the day it becomes usable, and what changed a decision. Count unfinished and withdrawn work separately. More drafts without more checked results means that there is a queue somewhere.

Then open
- `cache/agile/scrum.md`: the choice is Scrum.
- `cache/agile/kanban.md`: the choice is Kanban, or a limit inside a Sprint or a bet.
- `cache/agile/shape_up.md`: the choice is Shape Up, or only its appetite.
- Nothing more for the plain list. The project manager can use `subjects/keep_work_flowing.md` to keep it moving.
- `cache/agile/which_one_fits_one_person_and_several_agents.md`: one person checks and decides, and agents do the rest.
- `cache/phased/which_one_fits_regulated_or_fixed_scope_delivery.md`: a contract, a law or an approval fixes the scope, the date or the evidence.
- `cache/practices/which_one_fits_release_frequency_and_control.md`: finished work waits for a release.
- `cache/agile/which_one_fits_choosing_xp_practices.md`: the delay comes from mistakes, disputed examples or code that fails when it is joined, or the setting allows XP too.
- `cache/teams/which_one_fits_coordinating_teams.md`: work waits at another team's boundary.
