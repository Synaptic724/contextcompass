# Write the HLD or an SDD

Purpose
- Write a design down so clearly that the owner could find a mistake in it.

Use it when
- The purpose, the goals and the main parts are clear enough to write down.

Open first
- `templates/hld_template.md` or `templates/sdd_template.md`, and the agreed list on the ticket.

Steps
1. Fill in the sections you have answers for. Leave out the ones that don't apply.
2. Write each goal so that it could fail: a number, or a test.
3. For each decision, write the options, why this one won, and what would change it.
4. Follow one normal path through the parts, and one that goes wrong.
5. Write the first page last. It's the owner's: what they agree to, in their words, on one page.
6. Read it as the owner. Explain any word they haven't used, or drop it.
7. Check that there are no private details (see `agent_onboarding/default/general/skills/team/documents.md`) in it.
8. Try it out on paper (`subjects/test_a_design.md`). Then it's step 8 of the conversation.

When a part gets an SDD
- Suggest one where a mistake would really hurt, or where a method adds more than fits in an entry. The owner decides. Ask in plain words: "The rules for reserving get a document of their own, with your examples. Do you want to approve that one too?"
- When the owner doesn't want one, the same things go into a section of the HLD, or into a document next to it.

Write down
- `system_docs/design/hld.md`, or `sdd_<part>.md`. It's marked as a draft until the owner agrees. Commit it, also as a draft.

Stop when
- A section needs an answer that nobody has given. That becomes the next question.

Done when
- The owner could find a mistake in it.

The same in every working skill
- Take the ticket before you write on it, and read what was added since the last turn.
- Find a document's section through its index, and open only that section.
- When you're done, fill in your part, change the three lines at the top, let go of the ticket, and message the next agent. When you close a ticket, tell the project manager, and name what is left over.
- When something is missing, send it back with the question. Don't fill the gap with a guess.
