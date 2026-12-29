# Playbooks

Ways in which the roles of a software team can work together. **They describe, and don't order.** Each role keeps its own way to work, from its own
folder. Take what fits, leave out what doesn't, and settle a way that you like in the config, so that it's there the next time.

## What is the project in?

`phase` in `config/roles/general.yaml` says it. When it's empty, the `project_manager` can ask the owner.

| | **Active development** | **Maintenance** |
| --- | --- | --- |
| What it's about | Something new comes into being | What is there keeps working for the people who use it |
| Where the work comes from | A plan, from the front | What comes in from outside, and what is due |
| Where the weight lies | `architect` and `engineer` early, `design_engineer` right behind | `design_engineer` and `engineer`, with a `project_manager` who goes after what is due. The `architect` comes in when a promise is touched |
| What the `project_manager` watches | The order, and what blocks the next piece | What people wait for, and what runs out |
| How big a piece usually is | One that gives somebody something new | One repair, or one thing that is due |
| What is easily lost | The reasons, the standards and the docs, while it's fast | Improvements that nobody asks for, and knowledge that only one agent has |

A project can be in both: new features here, and people who use the rest. Then it helps to say which agent is on which side this week.

**Going over into maintenance** is a good moment to sit down together: the `architect` says which promises have to hold, the `design_engineer` whether the
docs are good enough for somebody new, the `engineer` what is fragile, and the `project_manager` what is due from now on. Going back into active
development is one, too: do the methods in the config still fit what is planned?

## The playbooks

They're in `team_onboarding/default/software_development/playbooks/`.

| What you have in front of you | Page |
| --- | --- |
| **Always** | |
| Tickets, boards, and who needs what: the project manager's rounds | `running_the_team.md` |
| Something slowly goes another way than was agreed, and any of you sees it | `watching_for_drift.md` |
| **Active development** | |
| Nothing is there yet, or only an idea | `a_new_project.md` |
| Something new comes into what is there | `adding_a_feature.md` |
| The design and the code don't fit together | `the_design_doesnt_fit.md` |
| What's wanted changes while it's being built | `the_plan_changes.md` |
| **Maintenance** | |
| People use it, and it has to go on working | `keeping_it_going.md` |
| Something is wrong, or might be, and nobody is stuck | `finding_defects.md` |
| Releases, backups, libraries, access, what it runs on | `managing_the_environment.md` |
| People are stuck right now, or wrong data goes out | `something_is_broken_now.md` |
| Old code that nobody has a design or docs for | `old_code.md` |

How two roles get along day by day is in `pairs/`, and who does what is in `WHO_IS_WHO.MD`.
