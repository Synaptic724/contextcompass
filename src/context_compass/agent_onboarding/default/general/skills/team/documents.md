# The team's documents

Purpose
- Know which document answers which question, who may change it, and what never goes in one.

Use it when
- You are about to read, write or ask for a change to a design doc, a context doc or a patch
- You have to know whether a design counts already
- You are about to write a name, an address or a value from a real system into any document or ticket

## Four kinds

| Kind | The question it answers | Written by | Read by |
| --- | --- | --- | --- |
| **HLD and SDD** | What is this for, how is it shaped, and why? | The owner and the architect | The two of them. The project manager also reads "For the owner" and section 1, for what was promised, and the sections that its ticket names. Others open the sections that a design names |
| **Design docs** | What must each part do today? | The architect, from the design patches | Developers and the design engineer |
| **Context docs** | What does the code do now? | The design engineer, from the code | Developers, and the design engineer. The architect uses them as a map, unless `design.architect_reads_code` is `false`. The project manager looks up single answers for the owner |
| **Patches** | What will the design docs and the context docs say once this is built? | The architect writes the design patch, the design engineer the docs patch | The developer who builds it, and whoever checks it or plans it |

| Kind | Where |
| --- | --- |
| HLD and design docs | `system_docs/design/`: `hld.md`, and the four design docs, each with its `_index.md` |
| SDD, and any other long page of a design | `sdd_<part>.md`. It lies in the folder of its design patch until all of it is built, and in `system_docs/design/` afterward. Name it by its file name only, so that nothing breaks when it moves |
| Decisions | What only one part has to know stands in its design entry, with the reason. What several parts build on, or what the owner agreed to, stands in the HLD. When there are many, each gets a record of its own in `system_docs/design/decisions/`, with an `INDEX.md` |
| Context docs | `system_docs/` |
| What a role specializes in, once the owner has chosen it, and what it wants to read at every start | `config/roles/<role>.yaml`. Only that role reads its file, and only that role writes in it. The reasons stand in the HLD, or on the plan ticket |
| Patches | `system_docs/patches/active/<id>/`. A finished one is deleted, and git keeps it. A ticket names it by its id, which finds it there |
| What the project manager writes, such as promises, gates, limits and the rules of a cycle | The plan ticket, and the service ticket once people use the software. No document of its own |
| What people read to use the software, such as the help text, the README, guides and examples | Next to the code that it explains. The developer keeps it, and changes it in the same commit |
| The owner's own rules for every agent, and a few lines on who the owner is | The project's `special_instructions/`, which every agent reads at its start. Rules for one role stand in `special_instructions/<role>/`, and only that role reads them. The project manager writes the rules down once the owner has said them. In `the_owner.md`, whoever hears something new adds a line |

## When a design counts

**A design is a patch until it's built.** The design docs only say what is signed off and built. So they say what counts today, and the patches say what is coming. Where the code breaks a line that was meant, the line stays, as a known difference with its ticket.

| The design is | What that means | Where it stands |
| --- | --- | --- |
| **a draft** | The owner hasn't signed it off. For `design.required_before_code`, it isn't a design yet. Nobody checks a plan against it or builds from it | `patches/active/` |
| **signed off** | The owner has said yes to it, by its name. Developers build from it | `patches/active/` |
| **worked in** | It's built. The architect has put it into the design docs | The design docs. The patch is deleted once nothing in its folder waits |
| **dropped** | The owner doesn't want it any more | Nowhere. The reason is on the ticket and in the HLD |

- **The top of each file says which it is.** "Signed off" comes with the day and the ticket that has the yes, and "worked in" with the day and the commit of the code.
- **One yes can cover several files, when each one is named.** What wasn't named is still a draft. So a yes to the HLD signs off no patch.
- **Only the owner signs off,** and never an agent. The architect asks them. The project manager asks at a gate, and when the architect gets no answer.
- **It takes another yes** when a promise, a limit, or a rule that always holds is new or changes. The same goes for what people see, and for a contract, a boundary or a lifecycle rule that is in use. Until then the old line counts, and the new one stands beside it in the patch, marked "draft".
- **It takes no other yes** for a link, a clearer word or a ticket number. The same goes for how a promise is kept, unless the owner has chosen that themselves, such as a method. The architect settles it, with the reason, and the work goes on. The owner sees it with the next sign-off. When a patch holds nothing else, its top says that it needs no sign-off, and it counts like a signed one.
- **"Built" means** that the code is in and tested, and that the context docs about it are confirmed. It doesn't have to be live. When the code is there already, as after a recovery, the design goes straight into the design docs after the yes.
- **The HLD stays in `design/`,** because it says where the whole is going. Its top says which version is signed off. A new section, or a new text for an old one, says "draft" in its heading until the next sign-off. The old text stays beside it, and counts until then.

**Open questions about the design stand in one place,** at the end of `src_architecture_design.md`: sorted by part, also for a part that is still a patch. A question is no design, so it needs no sign-off. The architect keeps the list, and takes a question out when it's answered.

**When a page speaks of "the design entry",** it means the entry in the design docs, as the design patch on your ticket changes it.

**Design docs that are older than this rule** can still hold plans and drafts. The architect sorts them once (`working/sort_the_design_docs.md` in its folder). A piece that was under way before goes on, and a new one waits for the sign-off.

## Design docs and context docs come in pairs

| Design doc: what must be true | Context doc: what the code does | From the HLD and SDD, it takes |
| --- | --- | --- |
| `src_architecture_design.md` | `src_architecture.md` | The main parts, what each owns, and who may use what. The goals and rules that cover the whole system |
| `src_components_design.md` | `src_components.md` | What one part promises, what it must always hold, and what its callers see when it fails. One entry for each part |
| `tests_architecture_design.md` | `tests_architecture.md` | Which kind of promise is proven how |
| `tests_components_design.md` | `tests_components.md` | The check for each promise of a part, with its expected results |

- **Each has an index.** Read the index, and open the section that you need. The HLD and an SDD have none, so go by their headings.
- **A part has the same name on both sides, and that name is the link.** Nobody keeps a list of links. A design patch uses it too, so a design can be written before there is any code.
- **A design doc says what must stay true.** It leaves files, classes and lines to the context doc. Otherwise the two say the same thing twice, and drift.

**When a pair disagrees,** neither side is simply out of date. The context doc is right about what the code does, and the design doc is right about what it should do. So nobody edits the difference away. If the design entry already names it as a known difference, it's work for the project manager to plan. So is a plain defect: the design is right, and the code breaks it. When the design doesn't fit, or nobody can say which side is right, it's a pushback.

## Where the details go

An entry fits on a page. A method often adds more: a contract with its outcomes, a catalog of events, use cases, a table of states, a word list, agreed cases.

- **They go into the SDD of that part.** When the part has none, they are a section of the HLD, or a page of their own, which goes the same way as an SDD.
- **The entry's line "Details" names the place.** Whoever plans, checks, builds or compares that part opens what the line names. Nobody else has to.
- **Expected results** and the numbers of a goal stand beside the check, in `tests_components_design.md`.

**What the owner agreed to is in the HLD and the SDDs.** When the HLD has to change, it changes first, and then the design patch. An SDD that is built changes like an entry, by a design patch. With no HLD yet, the ticket with the owner's answer is the record, and the patch points to it.

## Patches

A patch is a folder with two halves, and each has its own writer. Nobody else touches it.

| File | Written by | Once it's built, it goes into |
| --- | --- | --- |
| `component_design_patch_<part>.md`, one for each part, with its checks | Architect | `src_components_design.md` and `tests_components_design.md` |
| `architecture_design_patch.md`, only when something about the whole changes | Architect | `src_architecture_design.md` and `tests_architecture_design.md` |
| `component_patch_<part>.md`, one for each part | Design engineer | `src_components.md` and `tests_components.md` |
| `architecture_patch.md`, which says so when nothing about the whole changes | Design engineer | `src_architecture.md` and `tests_architecture.md` |

- **The first two are the design patch, and the last two the docs patch.** The design patch says what must be true, and the docs patch what the code will do. The developer's plan is something else: it says what the developer is going to do.
- **The folder is called by its ticket:** the number, and a few words, such as `200_refunds`. The design patch gets the number of the design's ticket, and the docs patch that of the piece. Then the docs patch names the design's folder at its top. When both are written on the same ticket, they share one folder.
- **Both are written before the code,** and hold only what applies. Each file follows its form, and a section without a change says that in a line. It says why, who decided, and what else was considered, in a line each when it's small.
- **A docs patch is needed when the context docs will have to say something else, or something more.** Line numbers, indexes and the graph are brought up to date without one. So is a new test for a promise that is already there. **A design patch is needed when the design will have to.** So a repair of a defect needs none.
- **When the code lands,** the design engineer merges the docs patch into the context docs, corrected to what was really built. Once the developer has confirmed them, the architect works the design patch in. When nothing in a folder waits any more, whoever was last deletes it.
- **A finished folder is deleted, because git keeps it.** Commit its last state first, and then delete it in a commit of its own that names the ticket. When git doesn't have the folder, it stays. What changed and why is on the ticket. To find an old patch: `git log --oneline --diff-filter=D --name-only -- context_compass/system_docs/patches`, and then `git show <commit>^:<file>`.
- **When several pieces build one design,** its folder stays in `active/` until the last one is built. After each piece, the architect works in what is there now, and the top of the file says which lines that is.
- **Nobody keeps a list of drafts.** What waits for a sign-off stands under "Waiting for the owner" on the Plan Board, with its folder.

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
