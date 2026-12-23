# Functional design: docs version

Purpose
- Keep it clear in the docs which code decides and which code acts, and catch code that mixes the two.

Use it when
- The design entry or the design ticket says that the part uses functional design.

What to write down, and what shows that the code has left it
- Write down every decision, with the facts that it gets and the results that it can return. Use the names from the code. Then you can compare the list with the design entry, line by line.
- Write down the order of the checks when one request can fail two of them.
- Write down which code acts: who reads the clock, who writes, who sends and who logs. Say which decision each one calls.
- Write down the guard: what a write compares, and which records that covers.
- Write down what the code does when an outside system doesn't answer.
- In a patch, look for a new case, a new fact, another order of the checks, a moved effect or a changed guard. Each of them changes the design. Check that the design says it first.
- Flag each of these, because the code has left the design:
  - a decision that reads the clock, runs a query, reads a setting or writes a log
  - a decision that gets a clock or a repository handed in, instead of the value
  - a function that edits what it was handed, instead of returning a new value
  - a case that the design doesn't have, or a last branch that returns something ordinary
  - a status text beside fields that are mostly blank
  - a plain save after a decision, with nothing compared
  - a missing reply that's recorded as a failure
