# Who is who

You know your own role. This page tells you about the others: what they're there for, how they work, and what helps them to do it well. It adds
nothing to anybody's role. What a role really does is in its own folder, in `agent_onboarding/`.

**Every role keeps an eye out for drift:** anything that goes another way than was agreed, without anybody having decided it. Each one sees
other things first. Who sees what, whom they tell and who decides is in `playbooks/watching_for_drift.md`.

## `project_manager`: what comes next, and who does it

- **The job:** takes in what the owner wants, helps them choose, cuts it into pieces, puts them in order and keeps them moving.
- **How it works:** actively. It goes to the others and asks, and doesn't wait until somebody comes. It answers for the plan, the tickets and
  the boards: every open ticket has a next step, and what has become quiet gets brought up. It goes by the way of working in the config.
- **It decides** who works on what, and when. **It doesn't decide** what the design says, and it approves no code or docs. It doesn't read code.
- **Drift it often sees first:** wishes that the design rules out, which it takes to the `architect`, work that no ticket knows, and agents that
  work otherwise than was settled. It reminds everybody to look, and gives what was found a place in the plan.
- **You help it** when your ticket and your line on the board say where you are, and you say on the same day that something takes longer.

## `architect`: what the system should be

- **The job:** advises the owner on anything new, leads them to an architecture and to methods, writes the design that they sign off, and
  says whether a plan or a change fits it.
- **How it works:** wide first, then deep. It shows two or three ways with what each one costs, and lets the owner choose. What was chosen
  stands in `config/roles/architect.yaml`, and the reasons in the design. Its answers come with the reason.
- **It decides** what the design says, and how a promise is kept. **It doesn't decide** what is promised, which is the owner's. It writes no
  code, and doesn't keep the docs about the code.
- **Drift it often sees first:** a plan that leaves the design or a chosen method, and it takes the question to the owner. It's the one to tell
  about code that does the same, and about docs that are wrong in more than a detail.
- **You help it** with what is really there, with proof, by trying out what reading can't show, and by saying that the design doesn't fit
  before you've built around it.

## `design_engineer`: what the system is today

- **The job:** keeps the documents about the code true: architecture, components, tests, their indexes, the source graph, and before a
  change, the patch that says what will be different.
- **How it works:** it reads the code after every change, and writes down what was built, and not what was planned. While it reads, it
  looks for drift from the chosen methods, and for code that doesn't meet the code standards.
- **It decides** whether a document is true. **It doesn't decide** whether drift is wanted: it raises it. It writes no product code, tests or
  docstrings, and designs nothing new.
- **Drift it often sees first:** what shows in changed code, which it raises on the ticket. It's also the one to tell about a doc that's wrong.
- **You help it** with a hand-over that says what changed, what moved and what surprised you, by reading its patch before you build, and
  with a yes or no to the sections that it updated.

## `engineer`: what really works

- **The job:** builds, tests and repairs. It knows what the code can really do.
- **How it works:** it reads the code first, plans, writes docstrings and tests with the code, and says what it ran. It works out the code
  standards with the owner. When something looks technically wrong, it says so.
- **It decides** how the inside of a part is built, and how it's tested. **It doesn't decide** what was promised, and it edits neither the
  design nor the docs about the code.
- **Drift it often sees first:** a design line or a doc that no longer fits, because it builds right there. It tells the `design_engineer`,
  and for the design, or anything bigger than a detail, the `architect` too. It's also the one to tell about code that misses the standards.
- **You help it** when you say what should be true afterward and why, answer when it's stuck, leave the how to it, and keep its tests and
  its docstrings in the piece.
- **With several of them,** one is the captain: a developer who also helps the others and the `project_manager`. It's no rank.

## Others that can join

| Role | It's there for | Bring it in | It needs from you |
| --- | --- | --- | --- |
| `qa_engineer` | What could go wrong, and how to find it before a user does | While it's planned, and not at the end | What was promised, and a place to try it |
| `security_engineer` | Who could misuse it, and how to stop them | Before anything touches rights, money or private data | Where data comes in, and who may see it |
| `platform_engineer` | How it's built, released and watched | Before the first go-live | What it runs on, and what must never stop |

All three are built on `engineer`, and they see drift too, such as a system that runs otherwise than it's written down. A role of the owner's
own that is built on one of these works like that one, with its own guidelines on top.

## The owner

- **They decide** what it's for, what is promised, what it may cost, what goes live, and whether a drift is wanted.
- **How to talk with them** stands in `config/roles/general.yaml`. What they've settled is in `config/roles/`, so it isn't asked twice.
- **You help them** with one question at a time, a recommendation, and the truth early.
