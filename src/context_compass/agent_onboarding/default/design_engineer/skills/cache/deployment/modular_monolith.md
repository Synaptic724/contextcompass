# Modular monolith: docs version

Purpose
- Record who uses whom and who writes what, so that every way around a module shows up.

Use it when
- A module is added, merged or split, or gets a new public operation, event, job or user.
- You compare the code with the module map in the design.
- A patch adds a state, or moves a fact to another module.

What to write down, and what shows that the code has left it
- For each module: its business purpose, the facts that only it changes, its public operations with their outcomes, its events, and the modules it may use.
- Two separate lists: "may use" for what the code names, and "calls" for what runs in one request, with its events and callbacks.
- For each process, job, script and report: the public operation it calls, and the database role it runs under.
- What commits together, as a sentence: "The order, its event and the reservation are saved together."
- In a patch with a new state, every place that it reaches: writers, database constraints, events, consumers, and old versions that still run.
- What you checked, and how. A green import check covers imports. It can't see SQL, wiring or jobs. Look there yourself: imports of data, nightly jobs, repair scripts, triggers, reports and migrations.
- The code has left the design when:
  - SQL outside a module names that module's tables
  - code imports another module's private file, or a private name through its public file
  - a dictionary with column names travels between modules
  - a module starts only after an unrelated one was loaded
  - two modules each commit half of one promise
  - two release pipelines change the same tables
  - a listener or a callback closes a cycle, or all processes share one database login, and the design rules that out
  - something that the design requires is missing, such as the log entry before a protected read
- Before you report a gap, check your own mapping and the version that really runs. Then say which it is: the code broke a promise, or the promise itself needs a decision.
