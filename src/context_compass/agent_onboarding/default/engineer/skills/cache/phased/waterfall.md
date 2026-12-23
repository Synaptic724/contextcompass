# Waterfall: coding version

Purpose
- Build what was agreed, so that others can rely on it early.

Use it when
- Your ticket names an approved version of the requirements and the design.
- The config or the ticket names waterfall.

What changes for you
- Build against a named version of the requirements and the design. A newer draft isn't agreed yet. The numbered requirements stand in sections 1 and 2 of the HLD.
- Add nothing that no requirement asks for. Nobody approved it, and no test covers it.
- Report a misfit at once. Don't work around it. Found late, it reaches back through everything built on it.
- Say what kind it is. The code breaks the agreement: fix it. Two parts disagree: the architect. The agreement misses something: the owner.
- Write tests from the requirements, not from the code. Otherwise both can share one wrong assumption, and everything passes. Test each limit case, and name the requirement in the test.
- A fix makes a new version, and old results don't count for it. Run every test again that leads to a changed part, and all the fast ones. Write down why the others didn't run.
- Merge often, switched off for users. Only the go-live decision turns it on.
- If a ticket takes longer than planned, say so the same day. It can move a promised date.
- Choices inside a part are yours, because nobody else relies on them.
