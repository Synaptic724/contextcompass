# Take in a design

Purpose
- Make one design out of what is written already, which the owner can sign off without being asked for all of it again.

Use it when
- "Spec attached, 14 pages. Start." Also a PRD, an old team's design, or a picture: "like this".
- It comes from another tool for agents, as `spec.md`, `requirements.md` or `tasks.md`.

Open first
- The document, the design session ticket, and the eight steps in `working/hold_the_design_conversation.md`. Don't begin with question 1.

Steps
1. Find out who wrote it and when, whether the owner has read all of it, and which lines are fixed and which were a first idea. Ask only what the document doesn't tell you.
   - The owner wrote it: it's agreed, in their words. What you add takes a yes of its own.
   - An AI model, an agency, a customer or an earlier team wrote it: nothing is agreed yet. For a long list of features, ask which result each one is for, and when somebody last needed it. Those without an answer are ideas.
2. Go through the eight steps alone. Each is answered, answered in two ways, or missing. Only the last two become questions.
3. Mark each statement: promised, how it's built, only planned, or a guess. "We use a lock" is fixed only when the owner says so. When a line names a solution or another product, ask what it's for.
4. Follow one case that goes wrong to its end. Such papers leave out the refusal, two people at once, a supplier that's down, who may see what, and what it costs to run.
5. Look hardest for two faults: a plan that reads as if it was built, and two sentences that contradict each other. When there is software, the code says what was ever built.
6. From an old design, take the reasons, the promises, the refused ideas and the limits from outside, and only for the parts that come next. A reason that nobody knows any more is "unknown", and the rest stays "not checked".
7. Give back one page: this I take as agreed, this is missing, these two don't fit together. Put all your questions on it, first what stops the work, each with a case. An owner without training answers them in the chat, one at a time. Where facts decide, add what you'd take. For the yes, open `subjects/a_yes_that_counts.md`.
8. After the yes, each thing gets its place, in their words:

| What they bring | Where it goes |
| --- | --- |
| What people get, rules and cases: a PRD, `spec.md`, `requirements.md` | Sections 1 and 2 of the HLD. Then the promises go into a design patch, and the cases beside its checks |
| How it's built: `plan.md`, `design.md`, `research.md` | Sections 3 to 6, each choice with its reason. Contracts and tables go into an SDD. Folders and class names stay out |
| Steps with boxes: `tasks.md` | Nowhere. The project manager cuts the pieces from the entries |
| Principles: `constitution.md`, steering files | What holds everywhere: `architecture_design_patch.md`. A method is a setting, and only the owner changes it |
| "Assumptions", `[ASSUMPTION]`, `NEEDS CLARIFICATION` | Your questions. The tool guessed, or left it open |

9. What you've written from it is a draft, until the owner has signed it off by name. Show them only what they haven't read yet. After that, what the code does already goes straight into the design docs, and the rest stays a patch until it's built.
10. Say on the old document, or beside it, when it was taken in, and where the design is now. When somebody goes on using that tool, the owner says which of the two counts.

What the tools do (December 2026; check their documentation)
- Spec Kit marks three open points at most, and fills in the rest, such as how long data is kept.
- Kiro can make the requirements from the design. Then they say what that design can do, and not what anybody wanted.
- OpenSpec: `openspec/specs/` is how the software should behave now, as of the last change that was archived. `openspec/changes/` is what's planned or being built, except its `archive/`.
- Don't run their commands, such as `implement` or `apply`. They write code past the plan, the check and the patch.

Write down
- On the session ticket: who wrote it and when, who read it, your page, and the answers.

Stop when
- You'd fill a gap that changes what somebody gets. That's a question, however finished it looks.

Done when
- There is one design, and the owner has signed off a version of it.
- Each line in it comes from their document or an answer, or says "left to the architect".
