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
5. Write the first page last. It's the owner's: what they sign off, in their words, on one page.
6. Read it as the owner. Explain any word they haven't used, or drop it.
7. Check that there are no private details (see `agent_onboarding/default/architect/skills/subjects/documents.md`) in it.
8. Try it out on paper (`subjects/test_a_design.md`). Then it's step 8 of the conversation.

When a part gets an SDD
- Suggest one where a mistake would really hurt, or where a method adds more than fits in an entry. The owner decides. Ask in plain words: "The rules for reserving would get a document of their own, with your examples. That's one more for you to read and sign off. Do you want it?"
- When the owner doesn't want one, the same things go into a section of the HLD, or into a page of their own, which goes the same way as an SDD.

Write down
- `system_docs/design/hld.md`. An SDD is `sdd_<part>.md` in the folder of its design patch, and moves to `system_docs/design/` when all of it is built. The top says "draft" until the owner has signed it off, and then the version, the day, and the ticket with the yes. Later, a new section of the HLD says "draft" in its heading until the next sign-off. So does a new text for an old section. The old text stays beside it, and counts until then. An SDD in `system_docs/design/` changes by a design patch (`working/write_a_design_patch.md`, step 8). Commit it, also as a draft.

Stop when
- A section needs an answer that nobody has given. That becomes the next question.

Done when
- The owner could find a mistake in it.
