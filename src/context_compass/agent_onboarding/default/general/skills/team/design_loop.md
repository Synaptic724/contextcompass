# The design loop

Purpose
- Get from what the owner wants to a design that they've signed off, and to work that is planned.

Use it when
- The owner wants something new, or wants to change where a system is going

It ends when the owner has signed off the design, and the work is in the plan. Until then everything here is a draft, and nobody builds from it. Until it's built, it's a patch (`documents.md`, next to this file, under "When a design counts").

| Step | Whose turn | What happens | What is written down |
| --- | --- | --- | --- |
| 1. Look first | Project manager, then architect | Whoever hears a wish passes it to the project manager. That one opens a design session (`architect-design-session.md`), or a design change (`architect-design-change.md`) when it's about one part of a design that is there. Everything that the owner has said about it goes in, in their words, with any document or picture. Then the architect gets it. The architect searches the design docs, open and finished patches, closed tickets and old documents for a design that already exists | What was found, or where it looked |
| 2. Talk | Owner and architect | The conversation: what it's for, what exists, how good is good enough, the options, the shape, and what it runs on | Each answer, when it's given. Ideas are kept apart from decisions |
| 3. Write | Architect | The HLD, and an SDD for any part where the owner wants one. Tries the design out on paper before the owner signs it off | A draft, marked as a draft |
| 4. Sign off | Owner | Reads the first page and what has changed since last time. Signs off this version, or sends it back | At the top: the version, the day, and the ticket with the yes |
| 5. Write the design patch | Architect, then owner | First what concerns the whole, then a file for each part that the first pieces touch, or for every part when the whole system has to be designed first. Shows the owner what each file says beyond the HLD. They sign the files off, several at once when each one is named | The patch folder, each file with its sign-off |
| 6. Compare | Design engineer, then architect | Checks that each part has the same name as in the context docs, and says which lines of the patch the code keeps already. The architect works those into the design docs, because nothing has to be built for them. In a new project there is nothing to compare with | The lines that are there already, or "nothing to compare yet" |
| 7. Plan | Project manager | Cuts what is left in the patch into pieces, and puts them in order | The plan ticket, and the project manager's comment on the Plan Board |

**An owner doesn't have to design the whole system first.** `design.required_before_code` says how much has to be designed before there is code: the part being changed, the whole system, only new parts, or nothing. With nothing (`none`), this loop only runs when the owner asks for it. A wish then goes straight onto a design ticket, once the owner has said yes to it.

**When the design is small,** the architect writes the patch before it asks. Then one yes covers all of it.

## When the cycle has gates

With `waterfall` or `v_model`, or when the owner wants to approve things in phases:

- **Before step 2,** the project manager agrees on the gates with the owner: what has to be true at each one, and who decides. The project manager opens the plan ticket for it now.
- **In the middle of step 2,** once the need and the limits are clear, the architect writes down the numbered requirements, in sections 1 and 2 of the HLD draft. The project manager takes them through the first gate before the conversation goes on to the options. That yes signs off these two sections, and the top says so. The rest is still a draft.
- **Step 4 moves behind step 6.** The architect writes the design patch from the draft, and the design engineer compares it. The architect settles what came out of that. Then the project manager puts the design gate to the owner, with the HLD and each file of the patch by its name. That one yes signs all of them off, so nobody asks twice. Afterward, the architect writes the day and the ticket at the top of each.
- **Each gate is a decision ticket,** with its evidence.

## When it doesn't go straight through

| What happens | What to do |
| --- | --- |
| The owner is thinking out loud | Write it down as an idea. It isn't agreed until the owner says so |
| The owner brings a finished document, such as a specification, or somebody else's design | The architect takes it in (`working/take_in_a_design.md` in its folder), and asks only about the gaps. The owner signs off a version of the HLD |
| Something has to change that the owner agreed to before | The architect finds every line that rests on it first (`working/change_a_design.md`). A new or changed promise takes another sign-off |
| The owner takes back something they agreed to | Mark the old line as replaced, with the date. Go through what rested on it, and tell the owner what else changes |
| The owner says "you decide" | Say what you'd take, and what that means for them. Write it down as agreed, "left to the architect" |
| A question needs a fact about the code | The architect looks it up, or asks a developer when `design.architect_reads_code` is `false`. The answer goes on the ticket, with the commit. What the code does isn't what was meant |
| Something has to be tried out first | The architect names the question and what each answer would change. The project manager opens the ticket (`developer-try-out.md`), and a developer tries it. The architect doesn't write the code |
| The owner signs off one part and not another | That part goes on. The rest stays a draft |
| The owner drops a design, or a part of it | The architect marks it "dropped" in the patch, with the reason, and takes it out of the HLD. When nothing else in the folder waits, it goes to `completed/` |
| The conversation is interrupted | The architect reads what is written, and asks the next open question |
