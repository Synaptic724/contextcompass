# V-model: design version

Purpose
- Write each promise together with the check that can prove it wrong, so that a mistake is found at the level where it was made.

Use it when
- The config or the ticket names the V-model. You lead its pairs of promise and check.

What changes for you
- **Every promise gets its check when it's agreed, at the same level.** For the whole system, a check on the whole system. For two parts, a check of the real join. Inside one part, a unit test.
- **Every need gets its own look in real use.** Kept promises don't show that the need is met.
- Give each promise the need it serves, its conditions, a pass rule, and what must not happen.
- **If nobody can write the pass rule, the promise isn't ready.**
- **Anyone can propose a pass rule. Only the owner makes it the rule for the whole system, and only the architect for a join or a part.**
- Give each promise to one part. If it spans two, one of them answers for the whole.
- Write down what both sides of a join agree on: the fields, their meaning, and what happens on failure.
- When every check passed and real use still misses the need, change the promise with the owner. The code did what it was told.
