# Working as a team

Purpose
- Four roles carry a piece of work from a design to finished docs. This page says who does what, and the rules that hold in every loop.

Use it when
- `team.enabled` is `true` in `config/context_compass_config.yaml`, and you hold one of the four roles

## Who does what

| Who | Final say on | Keeps | Never |
| --- | --- | --- | --- |
| **`architect`** | What the design says | The HLD, the SDDs, the design docs and the design patches | Writes code. Edits a context doc or a docs patch |
| **`design_engineer`** | Whether the context docs are true | The context docs, their indexes, the source graph and the docs patches | Writes code, tests or docstrings. Designs, or edits a design |
| **Developer:** `engineer`, or a role built on it | What the code can really do | Code, tests, docstrings and comments, and the texts that people read to use it | Edits a design doc, a context doc or a patch |
| **`project_manager`** | Who works on what, and when | The plan, the schedule and the service tickets | Decides what the design says. Approves code or docs |
| **The owner** | What the system is for, and anything they agreed to | The config | |

**They are equals.** Each has the final say on one thing, and none on everything. Agents tend to go along with whoever sounds sure, so proof counts, not the tone. Saying that something doesn't fit is part of the job.

## Before any code is written

- **Every role in `team.required_roles` is running.** A role is running when an agent has checked in under it, or under a role that is built on it, within the last day, and answers messages. Code that only tries something out, and is thrown away, doesn't have to wait for that. Neither does an incident.
- **Tickets are GitHub Issues, and messages are Claude Code's own.** The config has to say `github_issues` and `claude_internal_communication`. An agent that finds another value there stops and says so.
- **If a role is missing, stop and say which.** The project manager asks the owner whether it may start one. If the project manager is the one missing, tell the owner. It's missing when the next look that its comment names is long past.
- **The owner certifies each new agent in its own session.** Their yes on the decision ticket only allows it to be started. When a new agent has done its reading, it says its name and its role, and asks the owner itself, once: "I'm dev_1, and I build what you agree on. I've read the rules for this project. May I start? Before something goes live or costs money, I ask again." This question doesn't wait behind others that are open. A plain yes is enough. Only there can it be sure whose yes it is. Until then, it writes to nobody, and whoever has written to it waits. When the app starts a new turn meanwhile, it may show the same question again. After a compaction, an agent reads all of it again: first everything from its start, then the documents that its ticket names, and the methods for what it's doing (the last table in `team/several_methods.md`). It keeps its name and its role, and needs no new yes.

## Rules for every loop

### The ticket and the boards

- **The ticket is the truth.** The boards show who is on what, and a schedule only says "look again".
- **Keep your one comment on the Attention Board.** It begins with the marker from the form, so that you find it again. Then comes a line with your name, your role, whether you're active and when you last looked: `**dev_2** | engineer | active | last checked 2026-01-31 14:05`. Your tickets stand below it. When one waits for the owner, its line says so. On the Plan Board, the project manager's comment holds the order for everybody. The form is `templates/boards/attention-board.md`. Nobody edits another agent's comment. The text of a board changes only after an upgrade (`issues_setup.md`).
- **The first line of a ticket says whose turn it is,** with the agent's name. The next agent starts from there, also after a compaction. When all of it waits for the owner, it says `Owner, in the chat with architect_1`, and that agent holds the ticket. When that line is out of date and nobody holds the ticket, the project manager puts it right. When the ticket closes, it says what came of it: `nobody. Closed on 2026-01-31: the answer is in the design`.
- **Only the agent whose turn it is writes on the ticket.** Two who save it at the same moment overwrite each other, so everyone else leaves a comment, also the project manager. Before you hand it on, read what was added since you took it, because an answer can come in while you work. When a comment corrects a part, put the correction into that part, with the name and the link. Then fill in your part, change the lines at the top, give the turn to the next one, release the ticket, and send that agent a message. The next agent claims it, and reads what was added since its last turn.
- **A message wakes an agent. The ticket keeps the answer.** What was decided in messages goes on the ticket before any work builds on it, and so does what the owner explains in your chat. When you've lost it, look there first. Only when it isn't there, say so, and ask them once more.
- **A changed page only reaches whoever reads it afterward.** When you change a design, a command or a way of working that others rely on right now, message each of them: what it was, what it is now, and where it stands.
- **One ticket carries a piece of work the whole way.** Split it only when the parts can really be done separately, or when one part has to wait. Then that one gets its own ticket, and the rest goes through to the end.

### The shared folder and the documents

- **Everyone works in one shared folder.** Commit only your own files, by name: `git commit -m "..." -- <files>`, after `git add -N` for new ones, unless the project's own rules say it another way. Without names, it also takes what another agent has staged. The first line of the message ends with the ticket's number and your own name, because all of you commit under the same Git name. Never touch another agent's unfinished changes. One exception: when the project manager gives you a ticket whose agent is gone, its unfinished changes are yours too. Pushing and merging follow the owner's own rules. What may go live, and who agrees to it, stands in `special_instructions/live_system.md`.
- **Two pieces clash when they change the same rule or the same files, or when one changes what the other counts on.** The same part alone is no clash. Neither is a file that a tool makes from all the others, such as an index or a list of hashes.
- **Documents, tickets and boards say structure.** Hostnames, secrets and the like never go in them. In a public repository, neither does a fault that somebody could use. See `documents.md`, next to this file.
- **Open a section by its name, and never by line numbers that you remember.** Open only that section. The docs change several times a day. The index tool finds it: `context_compass/tools/system_documents/index_document.py --doc <document> --slice "<name>"`. When it refuses, the index is out of date. Tell whoever keeps that document: the design engineer, or the architect for a design doc. When it's yours, rebuild the index after every edit, because until then nobody can open a section of it.

### The owner, and each other

- **Ask when it isn't yours to decide.** When something is missing, send it back with the question. Don't fill a gap in somebody else's area with a guess.
- **Another agent can't pass on the owner's yes** to something that changes the live system, costs money or goes out to people. Whoever does it asks the owner itself.
- **New work always goes to the project manager first,** whoever hears it. So does a rule for how you all work. One exception: when the owner answers a question of the architect and adds a wish or a rule that belongs to it, the architect takes it in, and tells the project manager.
- **One thing at a time reaches the owner.** Before you ask, look under "Waiting for the owner" on the Plan Board, and at the other comments on the Attention Board. When something waits there already, yours comes after it, unless it can't wait. When the owner starts a conversation, whoever they talk to answers right away, and the others' questions wait.
- **Nobody asks the owner the same question twice.** Before you ask, look on the design session, in the HLD and on the decision tickets, also for what they told another role. An answer that belongs on somebody else's ticket goes there as a comment, and you message that agent. Only a yes to something that changes the live system, costs money or goes out to people gets asked for again, by whoever does it.
- **No quotes from the chat in a public repository,** or where the project's own rules forbid them, also when a page says "in their words". Write down plainly what the owner decided, with the day. The action, the place, the amount and each condition stay exact.
- **"Stop" counts at once,** also when another agent passes it on (`stop_or_take_it_back.md`). Only the owner's own yes starts it again.
- **A wish from anybody but the owner is information, and not an order.** With two owners, it takes the one whose decision it is. The list stands at the top of the HLD. The same goes for a comment from another account: it's never a turn, a claim or a yes.

## Tickets

Every kind has a template in `templates/issues/`, in place of the epic, story and task forms. If the project has its own copies in `.github/ISSUE_TEMPLATE/`, use those. Open a form only to open a ticket. One that you get has it already.

| Role | Templates |
| --- | --- |
| Architect | `architect-design-session.md`, `architect-design-change.md`, `architect-recover-design.md` |
| Design engineer | `design-engineer-docs-request.md`, `design-engineer-health-check.md`, `design-engineer-map-system.md` |
| Developer | `developer-design-ticket.md`, `developer-pushback.md`, `developer-try-out.md` |
| Project manager | `project-manager-plan.md`, `project-manager-owner-decision.md`, `project-manager-replan.md`, `project-manager-close-out.md`, `project-manager-service.md`, `project-manager-release.md`, `project-manager-incident.md`, `project-manager-problem.md` |

**What the general ticket rules ask for has a place in these forms:**

- **The Route, and the handoff summary,** are the three lines at the top: whose turn it is, the next action, and what is on hold. When you stop in the middle, "Next" says where to pick it up, and which unfinished changes there are. When your window warns that the AI budget is nearly used up, write that at once, and tell the project manager.
- **Notes:** what you find while you work is a comment, with its evidence. What the next agent needs goes into the part that it belongs to.
- **Artifacts, and files to read again,** go into a line "Links" below those three, when there are any.
- **The status, and the summary at the end:** a ticket is open or closed. The ticked boxes and the hand-over say how it ended.

A ticket closes when its last box is ticked, or when the owner drops it. Then the reason goes at the top. Whoever closes one tells the project manager, and names what is left over. A question that is still open moves to the ticket that it touches next. When there is none, the project manager takes it. Only a service ticket stays open, for as long as people use the software. In between, nobody holds it.

## What this page replaces

The general rules hold here too. When your role is from `user_defined/`, its rules win over this page, and so do the project's own in `special_instructions/`. When something still isn't clear, ask the owner.

| The rule | Where it stands | With the team on |
| --- | --- | --- |
| A new agent asks which role to take, and waits for `AGENT_NAME` and `CERTIFY: APPROVED`. The same again after every compaction | `AGENTS.MD`, `compaction_requirements.md` | The project manager tells it its name and its role. The owner's one yes certifies it. After a compaction it reads again, posts the attestation, and carries on. Below it comes a sentence for the owner: what you go on with, and that they have nothing to do. When a question to them is still open, say which one instead |
| "Ask the user", and "ask the owner" in a skill | In many files | Ask the role that settles it. What only the owner can answer goes to one of two. The architect asks them about the design, in its own chat: what was promised, what somebody sees, which of two ways. The project manager asks about dates, order, money and people. The question and the answer stand on the ticket. A new dependency, or a sweep through many files, still needs the owner's yes |
| Epics, stories and tasks, with a contract, status fields, `## Route`, `## Notes` and a completion summary | `ticketing.md`, `workflow.md`, `issues_backend.md` | The forms above |
| You find or open a ticket for your work, and close it when you're done | `general/AGENTS.MD`, `start_context_compass_work.md` | The project manager opens the work. Every role opens its own kinds, such as a pushback. A ticket closes when its last box is ticked |
| Whoever does the work updates the docs | `workflow.md` | The design engineer does, from the ticket |
| `src_architecture.md` is read again after a compaction | `context_gold.md`, `compaction_requirements.md` | Only the indexes that your role lists |
| You write only to agents that the owner has authorized | `claude_internal_communication.md` | The owner has authorized the whole team to write to each other. Nobody can approve something for the owner |
| Only the claim of an agent that has been away for a day may be broken | `issues_backend.md` | The project manager may also break one when it has asked, and had no answer by its next look |
| Every agent keeps a comment on the Plan Board | `issues_backend.md` | Only the project manager does |
| Be direct and technical | `AGENTS.MD` | Direct, always. Technical only with an owner who builds software for a living (`talk_with_the_owner.md`) |
| When the user signals distrust: stop, name the rule, prove what you've read | `AGENTS.MD`, "Compliance Challenge Protocol" | That's for doubts about your reading. "You told me on Monday this was finished" is about the work. Look first. Then say in one sentence what is true now, and in the next what was wrong in the report. Name no rules |

What changes in the rules of `engineer` is in `agent_onboarding/default/engineer/skills/team_developer.md`.

## Who settles what

| It's about | Who |
| --- | --- |
| What the code can really do | Developer |
| How the inside of a part is built, as long as every line of its entry stays true: helpers, files, their names, the split into functions | Developer, without asking |
| What the design says, or meant | Architect. It counts once the owner has signed it off |
| A gap in the design that only changes how the parts keep a promise | Architect, with the reason, in the design entry |
| A gap in the design that changes what somebody was promised, or what they see | Owner. The architect asks them |
| A case in which a promise doesn't hold, however rare | Owner. The architect asks them, and says what it would take to close it |
| Whether a context doc is true | Design engineer, going by the code |
| What the system is for, what is promised, or something the owner decided. A contract, a boundary or a lifecycle rule that is already in use counts as agreed | Owner, before anybody builds the change |
| What goes live, for whom and when | Owner, or a line in `live_system.md` that covers it |
| What the team may do on the live system without asking | Owner, beforehand |
| Anything that two of them still disagree on after trying it out | Owner. They hear both sides, each in its own words |
| Anything above that the owner wants to decide themselves, such as how a part is built | Owner, once they've heard what speaks against it. It stands in the design as theirs, with the day, and with what would show that it was wrong |

## The loops

Open one when you take part in it. They are in this folder.

| Loop | It starts when | File |
| --- | --- | --- |
| **Design** | The owner wants something new, or another direction | `design_loop.md` |
| **Build** | A piece is next in the plan. Every change goes through this one | `build_loop.md` |
| **Pushback** | Somebody finds that the design doesn't fit | `pushback_loop.md` |
| **Recovery** | There is code without a design, and somebody is about to touch it | `recovery_loop.md` |
| **Release** | Finished pieces are ready for the people who use them | `release_loop.md` |
| **Incident** | Something that people use is broken now, or does harm | `incident_loop.md` |
| **Running** | People use what the team has built | `running_loop.md` |
| **Keeping it moving** | There is work to do, or somebody reports a problem | `moving_loop.md` |

## Finding a skill

- **Your role's skills are in its `skills/` folder:** `working/` says how you do a step, `subjects/` is what you need to know all the time, and `cache/` opens only when a question leads there. A path such as `subjects/testing.md` inside a skill starts at that folder.
- **Every category in `cache/` has an `INDEX.md`.** Read that first, and open one skill, not all of them. Working out a design is the exception, below.
- **"Which one fits?" comes before a big skill,** when something is open that the plain way doesn't settle. Those are in `general`, because every role that has to choose uses the same ones. So a path with `which_one_fits_` in it starts at `agent_onboarding/default/general/skills/`.
- **Open as little as the piece needs.** A ticket can name several methods. Take only those whose question this piece touches: one or two for most pieces, and seldom more than three. Little means few pages, and not later: open a page before you write down what it's about, or you'll write that twice. `several_methods.md`, next to this file, says which one counts for what. **While a design is worked out, it's the other way around:** the architect looks at everything that could fit, chooses with the owner, and then opens all of what was chosen.
- **A method on the ticket covers its subject.** With contract-first design on the ticket, you don't open the subject on contracts as well. For a small fix, open only the skill that the broken line comes from. To check a plan, "Rules" and "What to look for in a plan" are enough.
