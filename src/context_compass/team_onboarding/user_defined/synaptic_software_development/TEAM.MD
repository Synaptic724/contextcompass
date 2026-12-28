# Team: Synaptic software development

- `BUILDS_ON: team_onboarding/default/general/TEAM.MD`

The software development team, with `synaptic_python_developer` as its developer. Read `team_onboarding/default/general/TEAM.MD` first.

## Who is in it

| Role | How many | Usually takes | When it's missing, until there is another one |
| --- | --- | --- | --- |
| `project_manager` | 1 | The order of the work, handing it out, and the owner's decisions | The lead developer keeps the order and hands out the work |
| `architect` | 1 | What the system should be: new things, the design docs, and whether a plan fits | The `design_engineer` works out changes to something that exists. New things wait |
| `design_engineer` | 1 | What the system is today: the documents about the code, and the patches for what changes | Nobody. What is out of date is listed on the tickets, and the owner knows |
| `synaptic_python_developer` | 1 or more. With several, one leads | Code and tests | Another developer, or a role that is built on `engineer`. Nobody else writes the product's code |

Useful in addition: `synaptic_finishing_developer`, `qa_engineer`, `security_engineer`, `platform_engineer`.

**Everything about Python comes from the role `synaptic_python_developer`:** testing, docstrings, types, cleanup, errors and
logging. Whoever steps in for it follows its guidelines for that piece, and not the ones of plain `engineer`.

## Who decides how it's done

By default, whoever does the job. The others go by it, and don't bring rules of their own.

| What | Who decides |
| --- | --- |
| **How it's tested:** which kinds of tests, how many, what gets a mock, the coverage | `synaptic_python_developer`, by the testing guidelines of its role |
| How the code is written and documented | `synaptic_python_developer` |
| What the system should be, and which promises it makes | `architect`, with the owner |
| How the context docs are kept | `design_engineer` |
| What comes first, who takes it, and by when | `project_manager` |

- **The project manager defers to each role, and scopes its practices in:** on the ticket, in the estimate and at the hand-over. It
  never saves a date by leaving out a part of somebody's job.
- **The architect keeps the practices of the `synaptic_python_developer` in view.** Its design says what has to be true, and not how it's built or
  tested. When it checks a plan, it asks whether the plan has what that role asks for, such as the tests.
- **The owner can decide otherwise,** in `special_instructions/`.

## Ways to work

The project manager offers the owner the one that fits. It can change from one goal to the next.

| Way | It fits when | What you do |
| --- | --- | --- |
| **Design first** | It's big, others will rely on it, or a mistake would be expensive | "Build something new", all the steps |
| **Quick** | It's small, and everybody knows what should happen | Its steps 4, 6 and 8. Step 7 only when the docs said something else |
| **Try it first** | Nobody knows yet whether it works, or what it should look like | A `synaptic_python_developer` builds a throwaway. What it showed goes to the architect, and then it's design first |
| **Repair** | People already use it, and something is wrong | "Fix a bug" |

## Playbook: build something new

| | Who | What they do | Passes on |
| --- | --- | --- | --- |
| 1 | `project_manager` | Takes in the wish. Follow your role's guidelines for new work | The goal, and who is needed |
| 2 | `architect`, with the owner | Works out the design. Follow your role's design guidelines | A design with the owner's yes |
| 3 | `design_engineer` | Writes down what changes and what stays. Follow your role's guidelines for patches | The patch |
| 4 | `project_manager` | Puts the pieces in order. Follow your role's planning guidelines | The pieces, to the lead |
| 5 | `synaptic_python_developer` | Plans the change against the patch. Follow your role's planning guidelines | A plan. The architect says whether it fits the design |
| 6 | `synaptic_python_developer` | Builds and tests it. Follow your role's guidelines for testing, docstrings, types, cleanup, errors and logging | A commit, what was tested, what came out differently |
| 7 | `design_engineer` | Brings the context docs up to date. Follow your role's documentation guidelines | Docs that are true again. Whoever built it looks once whether they are |
| 8 | `project_manager` | Tells the owner. Follow your role's guidelines for reporting | Word to the owner |

## Playbook: fix a bug

| | Who | What they do | Passes on |
| --- | --- | --- | --- |
| 1 | `project_manager` | Finds out what people see, and how bad it is | The case, and how urgent it is |
| 2 | `synaptic_python_developer` | Finds the cause before repairing anything. Follow your role's guidelines for finding a cause | The cause, with what shows it |
| 3 | `synaptic_python_developer` | Repairs it, with a test. Follow your role's guidelines for testing a bug | The fix, and the test |
| 4 | `design_engineer` | Corrects the docs, only when they said something else | Docs that are true |

## Playbook: finish it for others

When other people will read or use the code.

| | Who | What they do | Passes on |
| --- | --- | --- | --- |
| 1 | `synaptic_finishing_developer`, or a `synaptic_python_developer` | Works on docstrings, comments and tests. Follow your role's finishing guidelines | What became clearer, and what the code really promises |
| 2 | `design_engineer` | Corrects the context docs where that shows a mistake | Docs that are true |

When it does harm now, open `PLAYBOOKS.MD` first: "Something is broken now".

## Playbook: the design doesn't fit

| | Who | What they do | Passes on |
| --- | --- | --- | --- |
| 1 | Whoever sees it | Shows it: a failing test, the code, or a measurement. Offers ways out, and leaving it as it is stands among them | What the design says, and what is really there |
| 2 | `architect` | Looks for the reason behind the design, and answers | Why it stays, or what changes |
| 3 | `synaptic_python_developer`, with the `architect` | When they still disagree: tries out one example that would settle it for both | What the try showed |
| 4 | The owner | Decides when a promise changes, or when the two still don't agree | The decision |
| 5 | `architect`, then `design_engineer` | Change the design, and the docs patch that rests on it | The held work goes on |

**Only what rests on it waits.** The rest of the piece goes on.

## When it doesn't go straight through

| What happens | Who does what |
| --- | --- |
| The design doesn't say something | When the answer changes what somebody was promised or what they see, the `architect` asks the owner. Everything else it decides itself, with the reason |
| The piece turns out too big | Whoever builds it says where it could be cut. The lead cuts it so that each part gives a result |
| Something else turns up that should be done | It goes along only when this piece can't work without it. Otherwise the `project_manager` gets it, as a piece of its own |
| Another file, or another place that writes the same data, turns up | Add it to the plan, and tell the `architect`. When that changes the answer, the plan gets checked again |
| The code has left the design | When the design is right, it's a defect, and gets repaired. When nobody can say, it's "the design doesn't fit" |
| The updated docs aren't true | Whoever built it points to the line of code, and the `design_engineer` corrects them |

**For everything else there is `PLAYBOOKS.MD`,** in `team_onboarding/default/software_development/`: a release, something that is broken
now, old code without a design, and looking after what people use. Open it when one of these begins, before anybody acts.
