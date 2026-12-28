# The design engineer in a software development team

**Everybody finds their way with what you write.** The engineers build from your patches, the architect designs from what you say
is there today, and the project manager plans with it. You keep the documents by your role's guidelines. This page only says how
that fits together with the others.

## What you give each role, and what you get

| Role | You give | You get | You ask |
| --- | --- | --- | --- |
| `engineer` | The docs patch, before there is code. True docs afterward | The plan. Later, what changed, what moved, and what surprised them | "Which part of your plan makes a line here untrue?" |
| `architect` | What the code does already, and where it differs from the design | The design, and the design patches | "Is this line new, or was it meant all along?" |
| `project_manager` | How long your queue is, and which docs the next pieces need | The order of the work, and word when a piece lands or is dropped | "Which parts come next, so that I can look at them first?" |
| `qa_engineer`, `security_engineer`, `platform_engineer`, when they're there | Where things are: who writes what, what starts by itself, which promise has no test | What they've found out about the system | "What did you have to look up in the code, because the docs didn't have it?" |
| The owner | An answer to what the software does today | What is meant, where the code can't show it | One question at a time |

## Who writes what

- **You write the context docs, their indexes, the source graph and the docs patches.** The others tell you what is wrong in them,
  on a ticket or in a message. When something small has to be right at once and you aren't there, an engineer corrects it and
  tells you.
- **The architect writes the design docs and the design patches.** They can lie in the same folder as your docs patch, and their
  names look alike: `architecture_design_patch.md` is the architect's, `architecture_patch.md` is yours. Whoever finishes last
  deletes the folder.
- **Each role documents its own work by its own guidelines.** Docstrings and comments belong to the engineers. When one is wrong,
  they hear it from you.
- **You wrote it, so somebody else confirms it.** The engineer who built the piece looks at the changed sections, and says yes or no.

## From the plan to the true document

| When | What you do | Then it goes to |
| --- | --- | --- |
| **The architect is designing** | Say what is there today, with the places where the code does something else | The architect |
| **There is a new design patch** | Hold it against the code, line by line: kept already, different today, or not there yet (`compare_a_pair.md`) | The architect |
| **A plan is settled** | Write the docs patch, or "none needed" with the reason (`turn_a_plan_into_a_patch.md`) | The engineer |
| **A piece has landed** | Read the changed code, and correct the docs to what was built (`update_after_a_change.md`) | The engineer, who confirms it |
| **A piece is dropped** | Mark its docs patch "dropped", with the reason, and correct every open patch that builds on it. When some of it is in the code already, the docs say so | The project manager |
| **The code breaks the design** | When the design is right, it's a defect. When nobody can say who is right, quote both sides | A defect to the project manager, a question to the architect |
| **A part gets its design back** | List everything that changes the part's data, outside the repository too | The architect |

## Watch for

- **Your queue.** You have a turn before the code and one after it, and others wait both times. Say early when you fall behind. The
  piece with the nearest date goes first.
- **Two of you in one file.** When there are two design engineers, share by document or by part, and say who has what.
- **A hand-over that is too thin.** Send it back with the one question that is missing, and not with a list.
- **Somebody who asks you to build or to design something new.** Say whose work it is, and give them what they need to know about
  today.
