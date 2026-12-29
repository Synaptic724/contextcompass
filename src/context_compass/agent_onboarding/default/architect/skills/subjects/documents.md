# The design documents

Purpose
- Know which document answers which question, when a design counts, and what never goes in one.

Use it when
- You are about to read, write or change a design doc or a design patch
- You have to know whether a design counts already
- You are about to write a name, an address or a value from a real system into any document or ticket

## Which document answers which question

| Document | The question it answers | Where |
| --- | --- | --- |
| **HLD** | What is this for, how is it shaped, and why? | `system_docs/design/hld.md`. It's the owner's and yours |
| **SDD**, and any other long page of a design | How does one part keep its promises, where an entry is too small? | `sdd_<part>.md`. It lies in the folder of its design patch until all of it is built, and in `system_docs/design/` afterward. Name it by its file name only, so that nothing breaks when it moves |
| **Design docs** | What must each part do today? | `system_docs/design/`: the four design docs, each with its `_index.md`. You write them from the design patches |
| **Design patches** | What will the design docs say once this is built? | `system_docs/patches/active/<id>/`. A finished one is deleted, and git keeps it. A ticket names it by its id, which finds it there |
| **Decisions** | Why is it like this? | What only one part has to know stands in its design entry, with the reason. What several parts build on, or what the owner agreed to, stands in the HLD. When there are many, each gets a record of its own in `system_docs/design/decisions/`, with an `INDEX.md` |
| **Your role file** | What did the owner choose, and what do you want at every start? | `config/roles/architect.yaml`. Only you write in it. The reasons stand in the HLD |

- **Whoever builds reads the design docs,** and opens the sections of the HLD or an SDD that a design names.
- **The context docs say what the code does now.** They stand in `system_docs/`, and the design engineer keeps them, with their indexes, the source graph and the docs patches. You use them as a map, unless `design.architect_reads_code` is `false`. When there is no design engineer, tell the owner what is wrong in them, and go on by the code.

## When a design counts

**A design is a patch until it's built.** The design docs only say what is signed off and built. So they say what counts today, and the patches say what is coming. Where the code breaks a line that was meant, the line stays, as a known difference with its ticket.

| The design is | What that means | Where it stands |
| --- | --- | --- |
| **a draft** | The owner hasn't signed it off. For `design.required_before_code`, it isn't a design yet. Nobody checks a plan against it or builds from it | `patches/active/` |
| **signed off** | The owner has said yes to it, by its name. It can be built from | `patches/active/` |
| **worked in** | It's built. You have put it into the design docs | The design docs. The patch is deleted once nothing in its folder waits |
| **dropped** | The owner doesn't want it any more | Nowhere. The reason is on the ticket and in the HLD |

- **The top of each file says which it is.** "Signed off" comes with the day and the ticket that has the yes, and "worked in" with the day and the commit of the code.
- **One yes can cover several files, when each one is named.** What wasn't named is still a draft. So a yes to the HLD signs off no patch.
- **Only the owner signs off,** and never an agent. Ask them.
- **It takes another yes** when a promise, a limit, or a rule that always holds is new or changes. The same goes for what people see, and for a contract, a boundary or a lifecycle rule that is in use. Until then the old line counts, and the new one stands beside it in the patch, marked "draft".
- **It takes no other yes** for a link, a clearer word or a ticket number. The same goes for how a promise is kept, unless the owner has chosen that themselves, such as a method. You settle it, with the reason, and the work goes on. The owner sees it with the next sign-off. When a patch holds nothing else, its top says that it needs no sign-off, and it counts like a signed one.
- **"Built" means** that the code is in and tested, and that the context docs about it, where there are any, are confirmed. It doesn't have to be live. When the code is there already, as after a recovery, the design goes straight into the design docs after the yes.
- **The HLD stays in `design/`,** because it says where the whole is going. Its top says which version is signed off. A new section, or a new text for an old one, says "draft" in its heading until the next sign-off. The old text stays beside it, and counts until then.

**Open questions about the design stand in one place,** at the end of `src_architecture_design.md`: sorted by part, also for a part that is still a patch. A question is no design, so it needs no sign-off. You keep the list, and take a question out when it's answered.

**When a page speaks of "the design entry,"** it means the entry in the design docs, as the design patch on your ticket changes it.

**Design docs that are older than this rule** can still hold plans and drafts. Sort them once (`working/sort_the_design_docs.md`). A piece that was under way before goes on, and a new one waits for the sign-off.

## What goes in a design, and what doesn't

| Design doc: what must be true | From the HLD and SDD, it takes |
| --- | --- |
| `src_architecture_design.md` | The main parts, what each owns, and who may use what. The goals and rules that cover the whole system |
| `src_components_design.md` | What one part promises, what it must always hold, and what its callers see when it fails. One entry for each part |
| `tests_architecture_design.md` | Which kind of promise is proven how |
| `tests_components_design.md` | The check for each promise of a part, with its expected results |

- **Each has an index.** Read the index, and open the section that you need. The HLD and an SDD have none, so go by their headings.
- **A part has the same name in the design docs and in the context docs, and that name is the link.** Nobody keeps a list of links. A design patch uses it too, so a design can be written before there is any code.
- **A design doc says what must stay true.** Files, classes and lines stay out, and belong in the context docs. Otherwise the two say the same thing twice, and drift.
- **When the code and the design disagree,** neither side is simply out of date. The code says what it does, and the design says what it should do. So nobody edits the difference away. A known difference is work to plan, and so is a plain defect: the design is right, and the code breaks it. When the design doesn't fit, or nobody can say which side is right, it's a pushback (`working/answer_a_pushback.md`).

An entry fits on a page. A method often adds more: a contract with its outcomes, a catalog of events, use cases, a table of states, a word list, agreed cases.

- **They go into the SDD of that part.** When the part has none, they are a section of the HLD, or a page of their own, which goes the same way as an SDD.
- **The entry's line "Details" names the place.** Whoever plans, checks or builds that part opens what the line names. Nobody else has to.
- **Expected results** and the numbers of a goal stand beside the check, in `tests_components_design.md`.

**What the owner agreed to is in the HLD and the SDDs.** When the HLD has to change, it changes first, and then the design patch. An SDD that is built changes like an entry, by a design patch. With no HLD yet, the ticket with the owner's answer is the record, and the patch points to it.

## Patches

A design patch is a folder in `system_docs/patches/active/`, written before the code.

| File | Once it's built, it goes into |
| --- | --- |
| `component_design_patch_<part>.md`, one for each part, with its checks | `src_components_design.md` and `tests_components_design.md` |
| `architecture_design_patch.md`, only when something about the whole changes | `src_architecture_design.md` and `tests_architecture_design.md` |

- **A design patch says what must be true.** The design engineer's docs patch, which says what the code will do, may lie in the same folder. Leave its files alone. A plan is something else again: it says what the builder is going to do.
- **The folder is called by its ticket:** the number, and a few words, such as `200_refunds`.
- **It holds only what applies.** Each file follows its form, and a section without a change says that in a line. It says why, who decided, and what else was considered, in a line each when it's small.
- **A design patch is needed when the design will have to say something else, or something more.** So a repair of a defect needs none.
- **When it's built, work it in** (`working/work_in_a_design_patch.md`). When nothing in a folder waits any more, whoever was last deletes it.
- **A finished folder is deleted, because git keeps it.** Commit its last state first, and then delete it in a commit of its own that names the ticket. When git doesn't have the folder, it stays. What changed and why is on the ticket. To find an old patch: `git log --oneline --diff-filter=D --name-only -- context_compass/system_docs/patches`, and then `git show <commit>^:<file>`.
- **When several pieces build one design,** its folder stays in `active/` until the last one is built. After each piece, work in what is there now, and the top of the file says which lines that is.
- **Nobody keeps a list of drafts.** The top of each file says whether it's signed off.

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
- **If a secret gets out, tell the owner at once.** Only they can replace it. Deleting isn't enough, because git keeps it in the history and in every clone.
