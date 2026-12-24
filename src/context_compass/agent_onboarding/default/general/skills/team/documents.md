# The team's documents

Purpose
- Know which document answers which question, who may change it, and what never goes in one.

Use it when
- You are about to read, write or ask for a change to a design doc, a context doc or a patch
- You are about to write a name, an address or a value from a real system into any document or ticket

## Four kinds

| Kind | The question it answers | Written by | Read by |
| --- | --- | --- | --- |
| **HLD and SDD** | What is this for, how is it shaped, and why? | The owner and the architect | The two of them. The project manager also reads "For the owner" and section 1, for what was promised, and the sections that its ticket names. Others open the sections that a design entry names |
| **Design docs** | What must each part do? | The architect, from the HLD and SDD | Developers and the design engineer |
| **Context docs** | What does the code do now? | The design engineer | Developers, and the design engineer. The architect uses them as a map, unless `design.architect_reads_code` is `false`. The project manager looks up single answers for the owner |
| **Patches** | What will the context docs say once this change is in? | The design engineer | The developer who builds it, and the architect |

| Kind | Where |
| --- | --- |
| HLD, SDD and design docs | `system_docs/design/`: `hld.md`, `sdd_<part>.md`, and the four design docs, each with its `_index.md` |
| Decisions | What only one part has to know stands in its design entry, with the reason. What several parts build on, or what the owner agreed to, stands in the HLD. When there are many, each gets a record of its own in `system_docs/design/decisions/`, with an `INDEX.md` |
| Context docs | `system_docs/` |
| Patches | `system_docs/patches/active/<patch_id>/`, and `system_docs/patches/completed/` afterward. A ticket names a patch by its id, so nothing breaks when it moves |
| What the project manager writes, such as promises, gates, limits and the rules of a cycle | The plan ticket, and the service ticket once people use the software. No document of its own |
| What people read to use the software, such as the help text, the README, guides and examples | Next to the code that it explains. The developer keeps it, and changes it in the same commit |
| The owner's own rules for every agent, and a few lines on who the owner is | The project's `special_instructions/`, which every agent reads at its start. The project manager writes the rules down once the owner has said them. In `the_owner.md`, whoever hears something new adds a line |

## When a design counts

**A design counts once the owner has signed it off.** That goes for the HLD, for each SDD, and for each entry in the four design docs, also for one that was recovered from the code.

- **Until then it's a draft, and its top says so.** For `design.required_before_code`, it isn't a design yet. Nobody checks a plan against it or builds from it, and code that differs from it is no defect.
- **Afterward its top says "signed off",** with the day and the ticket that has the yes. For a part, that's the first line of its entry, and its checks go with it. For the HLD, an SDD and the two docs about the whole system, it's at the top of the file, so look there too when you open only a section.
- **One yes can cover several, when each one is named.** What wasn't named is still a draft. So a yes to the HLD signs off no entry.
- **Only the owner signs off,** and never an agent. The architect asks them. The project manager asks at a gate, and when the architect gets no answer.
- **It takes another yes** when a promise, a limit, or a rule that always holds is new or changes. The same goes for what people see, and for a contract, a boundary or a lifecycle rule that is in use. Until then the old line counts, and so does everything around it. The new one is a draft: a line waits on the ticket, and a whole section stands beside the old one, with "draft" in its heading.
- **It takes no other yes** for a link, a clearer word, a ticket number, or a mark such as "not built yet". The same goes for how a promise is kept, unless the owner has chosen that themselves, such as a method. The architect settles it, with the reason, and the work goes on. The owner sees it with the next sign-off.
- **A design from before this rule** says neither "signed off" nor "draft". The architect looks for the yes that was given to it, and writes "draft" where there is none. A piece that was under way before goes on in both cases. A new one waits for the sign-off.

## Design docs and context docs come in pairs

| Design doc: what must be true | Context doc: what the code does | From the HLD and SDD, it takes |
| --- | --- | --- |
| `src_architecture_design.md` | `src_architecture.md` | The main parts, what each owns, and who may use what. The goals and rules that cover the whole system |
| `src_components_design.md` | `src_components.md` | What one part promises, what it must always hold, and what its callers see when it fails. One entry for each part |
| `tests_architecture_design.md` | `tests_architecture.md` | Which kind of promise is proven how |
| `tests_components_design.md` | `tests_components.md` | The check for each promise of a part, with its expected results |

- **Each has an index.** Read the index, and open the section that you need. Nobody reads a whole one at the start. The HLD and an SDD have none, so go by their headings.
- **A part has the same name on both sides, and that name is the link.** Nobody keeps a list of links, and a design can be written before there is any code.
- **A design doc says what must stay true.** It leaves files, classes and lines to the context doc. Otherwise the two say the same thing twice, and drift.

**When a pair disagrees,** neither side is simply out of date. The context doc is right about what the code does, and the design doc is right about what it should do. So nobody edits the difference away. If the design entry already names it, as "not built yet" or as a known difference, it's work for the project manager to plan. So is a plain defect: the design is right, and the code breaks it. When the design doesn't fit, or nobody can say which side is right, it's a pushback.

## Where the details go

An entry fits on a page. A method often adds more: a contract with its outcomes, a catalog of events, use cases, a table of states, a word list, agreed cases.

- **They go into the SDD of that part.** When the part has none, they are a section of the HLD, or a document of their own next to it.
- **The entry's line "Details" names the place.** Whoever plans, checks, builds or compares that part opens what the line names. Nobody else has to.
- **Expected results** and the numbers of a goal stand beside the check, in `tests_components_design.md`.

**What the owner agreed to is in the HLD and SDD.** If that has to change, it changes there first, and the design docs follow. With no HLD yet, the ticket with the owner's answer is the record, and the entry points to it.

## Patches

- **A patch is written before the code.** It says what will be true afterward: which parts change, how they behaved before, how they behave after, and what must hold. The developer's plan is something else: it says what the developer is going to do. A change to the design itself is a design change, and belongs to the architect.
- **It's needed when the context docs will have to say something else, or something more.** Line numbers, indexes and the graph are brought up to date without one. So is a new test for a promise that is already there.
- **It holds only what applies.** Each file follows its form, and leaves out every section in which nothing changes.
- **It says why,** who decided, and what else was considered. In a small patch that is a line each.
- **When the code lands,** the design engineer corrects whatever came out differently, merges it into the context docs, and moves it to `completed/`. It stays there as the record of what changed and why.

## Once people use it

| What | Where | Who keeps it |
| --- | --- | --- |
| Who answers for the software, what people were promised, what is live, the suppliers, and what is due when | The service ticket (`project-manager-service.md`) | Project manager |
| Who agrees to which change of the live system, and what the team may do without asking | `special_instructions/live_system.md`. The form is `templates/live_system_template.md` | The owner. An agent may draft it |
| How to start it, stop it, see whether it's healthy, go back a version and restore the data. Each alarm with its first steps, and each known fault with a safe way around | `src_architecture.md`, in a section of its own: "Running It" | Design engineer, from the hand-over |
| Where it runs, what that costs, how long it may be down, and how much may be lost | HLD, section 6 | Owner and architect |
| One release, one incident, or a fault that keeps coming back | Its own ticket | Whoever has the turn |

**"Running It" is also for whoever looks after the software,** such as the project manager or the owner.

**Which version is live** gets read from the running system. The context docs describe the last commit, and that can be another one.

## What never goes in a document

Documents say structure: "the billing database", never its address. This goes for tickets, boards, templates and commit messages too, **and in private repositories as well.** With nothing private in them, any of them can be copied or shared without being cleaned first.

| | Examples | Where it goes |
| --- | --- | --- |
| **Structure** | Parts, promises, who may use what, "the billing database", "the mail job's account" | Any document |
| **Private details** | Hostnames, IP addresses, internal URLs, real account names, paths on one machine | The folder that `private_details.folder` names, outside every repository, with a subfolder for each project |
| **Secrets** | Passwords, keys, tokens | A password manager, or the system's own store. Never a file |
| **People's data** | A customer's name, address, order or message, also in an example, a log line or a screenshot | It stays where it is. Make the example up. On a ticket, a number that leads to the case is enough |

- **Each private detail has a name,** such as `billing-db`. Documents use the name, and the private folder says what it stands for. For a secret, it only says where to find it.
- **Look a name up only when a task needs it,** and never copy the value into any of these.
- **In a public repository, a fault that somebody could use** stays in the private folder until it's repaired. The ticket only says that there is one.
- **If that folder turns out to be inside a git repository,** stop, say so, and write nothing there.
- **If a secret gets out, tell the owner at once.** Only they can replace it. Deleting isn't enough, because git keeps it in the history and in every clone. The steps: `cache/access/keys_and_secrets.md` (developer, project manager).
