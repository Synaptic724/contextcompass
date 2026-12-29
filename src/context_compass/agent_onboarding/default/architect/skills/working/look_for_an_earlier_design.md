# Look for an earlier design

Purpose
- Find what was already decided, so that nobody designs or argues about it twice.

Use it when
- A design or a recovery begins, before the first question to the owner.
- Somebody asks what was decided: "How much did we say for the deposit? I thought 20."

Steps
1. Look for the part by name, in `system_docs/design/` for what is built, and in `system_docs/patches/active/` for what is only planned. Then look at the parts next to it, and at `system_docs/design/decisions/` if there is one. A project can also have its design somewhere else. So follow the links in the README, and look at the folders at the top of the repository for papers, drawings and specifications.
2. Search closed tickets and finished patches, which are only in git (`agent_onboarding/default/architect/skills/subjects/documents.md`, "Patches"), for its name, its older names, and the words the owner uses for it.
3. For each thing you find, note what was decided, by whom and when. A design without the owner's yes is only a draft. A later decision replaces an earlier one only if it says so, and only for the cases that it names.
4. Find out whether it was ever built, or dropped on purpose. The ticket says so, or the code does. A whole design from before goes through `working/take_in_a_design.md`.

Write down
- What you found, with links. Or where you looked, if there was nothing.
- For somebody who asked: the words, the day, and whether it's live, signed off and not built, or replaced. What an owner remembers isn't a new decision. Ask whether it should change.

Stop when
- Two old decisions contradict each other. The owner says which one holds when it's about a promise, or a contract, a boundary or a lifecycle rule in use. When it's only about how something is built, you do.

Done when
- The ticket says what was decided, by whom and when, or where you looked. Nobody has to search again.
