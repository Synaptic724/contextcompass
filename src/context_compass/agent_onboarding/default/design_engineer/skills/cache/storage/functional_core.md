# Functional core, imperative shell: docs version

Purpose
- Keep it visible which code decides and which code acts, and notice when the core starts to look at the world.

Use it when
- A design entry or a design ticket names a functional core (pure decisions, with a shell around them that reads, saves and sends).

What to write down, and what shows that the code has left it
- **Each decision with a core:** the ways in that use it, the facts that it gets, and its results by name. "Couldn't decide" is one of its own, apart from every refusal.
- **The module that has to stay free of effects.**
- **The moment that counts** for a rule with a deadline, and who saves it.
- **The shell:** who reads each fact, and what guards it at the save: a version, a constraint or a lock.
- **Each effect:** where it's saved, who sends it, and what's promised, such as "at least one attempt".
- The code has left the design when:
  - the core imports a database, a network client, a clock, a setting or a logger, or gets one handed in
  - the shell has a condition on a product type, an amount or a deadline
  - another way in decides the same rule by itself
  - a fact that the decision used has no guard at the save
  - a message goes out before the commit, or after it without a saved row
  - a timeout comes out as a refusal
- A plain handler beside it is no break, when the design gives a core only to some decisions.
- When a core only passes values through, its reason may be gone. Report that to the architect.
