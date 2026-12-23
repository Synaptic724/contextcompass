# The design loop

Purpose
- Get from what the owner wants to a design that they agreed to, and to work that is planned.

Use it when
- The owner wants something new, or wants to change where a system is going

It ends when the owner has agreed to a design, and the work is in the plan.

| Step | Whose turn | What happens | What is written down |
| --- | --- | --- | --- |
| 1. Look first | Project manager, then architect | Whoever hears a wish passes it to the project manager. That one opens a design session (`architect-design-session.md`), or a design change (`architect-design-change.md`) when it fits into one part that has a design. Everything that the owner has said about it goes in, in their words, with any document or picture. Then the architect gets it. The architect searches closed tickets, finished patches and old documents for a design that already exists | What was found, or where it looked |
| 2. Talk | Owner and architect | The conversation: what it's for, what exists, how good is good enough, the options, the shape, and what it runs on | Each answer, when it's given. Ideas are kept apart from decisions |
| 3. Write | Architect | The HLD, and an SDD for any part where the owner wants one. Tries the design out on paper before anybody agrees to it | A draft, marked as a draft |
| 4. Agree | Owner | Reads the first page and what has changed since last time. Agrees, or sends it back | The version, who agreed, and when |
| 5. Turn it into design docs | Architect | First the two about the whole system, then one entry for each part that the first pieces touch, or for every part when the whole system has to be designed first. Marks "not built yet" where that's true | The design docs |
| 6. Compare | Design engineer | Checks that each entry has the same name as its part in the context docs, and lists what in the code doesn't match yet. In a new project it says that there is nothing to compare with | The list, or "nothing to compare yet" |
| 7. Plan | Project manager | Puts the work in order | The plan ticket, and the project manager's comment on the Plan Board |

**An owner doesn't have to design the whole system first.** `design.required_before_code` says how much has to be designed before there is code: the part being changed, the whole system, only new parts, or nothing. With nothing (`none`), this loop only runs when the owner asks for it. A wish then goes straight onto a design ticket, once the owner has said yes to it.

## When the cycle has gates

With `waterfall` or `v_model`, or when the owner wants to approve things in phases:

- **Before step 2,** the project manager agrees on the gates with the owner: what has to be true at each one, and who decides. The project manager opens the plan ticket for it now.
- **In the middle of step 2,** once the need and the limits are clear, the architect writes down the numbered requirements, in sections 1 and 2 of the HLD draft. The project manager takes them through the first gate before the conversation goes on to the options.
- **Step 4 moves behind step 6.** The architect writes the design docs from the draft, and the design engineer compares them. Then the project manager puts the design gate to the owner, who isn't asked twice that way. After the yes, the architect writes the version and the day on the HLD.
- **Each gate is a decision ticket,** with its evidence.

## When it doesn't go straight through

| What happens | What to do |
| --- | --- |
| The owner is thinking out loud | Write it down as an idea. It isn't agreed until the owner says so |
| The owner brings a finished document, such as a specification, or somebody else's design | The architect takes it in (`working/take_in_a_design.md` in its folder), and asks only about the gaps. The owner agrees to a version of the HLD |
| Something has to change that the owner agreed to before | The architect finds every line that rests on it first (`working/change_a_design.md`) |
| The owner takes back something they agreed to | Mark the old line as replaced, with the date. Go through what rested on it, and tell the owner what else changes |
| The owner says "you decide" | Say what you'd take, and what that means for them. Write it down as agreed, "left to the architect" |
| A question needs a fact about the code | The architect asks a developer, and the answer goes on the ticket |
| Something has to be tried out first | The architect names the question and what each answer would change. The project manager opens the ticket (`developer-try-out.md`), and a developer tries it. The architect doesn't write the code |
| The owner agrees to one part and not another | The agreed part goes on. The rest stays open |
| The conversation is interrupted | The architect reads what is written, and asks the next open question |
