# V-model: coding version

Purpose
- Give each promise a test at its own level, with a result that others can rely on.

Use it when
- The config or the ticket names the V-model.

What changes for you
- Name each test after the promise it proves. A failure then shows what it threatens, and a change shows what to run again.
- Write the test from the promise, not from the code. Otherwise both can share one mistake.
- **A unit test never proves a promise of the whole system.** It can't see what the other parts send.
- Test each join with the real other side. A stand-in that you wrote shares your misunderstanding, and the test still passes.
- **A pass with a stand-in leaves the real check open.** Write down what it doesn't imitate.
- **Every result names the version it ran on: the commit, and each outside part that could affect it.** Add what the run didn't cover. A pass on an earlier commit is history.
- **An inconclusive run isn't a pass.** The missing values can be the bad ones. Run it again.
- "Fixed" is a claim. Close a defect when the failed check, and those the fix could affect, pass on the new commit.
- **If nobody can write the pass rule, the promise isn't ready.** Send it back to the architect before you build.
