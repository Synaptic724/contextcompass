# Formal specification: docs version

Purpose
- Keep a checked rule, its premises and the code that carries it in line, and notice when the code does something that was never checked.

Use it when
- A design entry names a property that was checked or proved
- A change touches a step, a lock, a transaction, a retry or a writer that such a property depends on

What to write down, and what shows that the code has left it
- **The property.** Write it word for word as the owner agreed to it, under the same name as in the model, the code and the data check. The code has left it when the words or the check got weaker and the owner didn't decide that.
- **The kind of claim.** Write "checked for these sizes", "proved under these premises" or "tested on these runs". Never write only "verified".
- **The writers.** Write every path in the code that changes the data. The code has left it when an import, a job, an admin screen or a second service writes the data and the model doesn't know it.
- **The steps.** Write which changes happen completely or not at all. The code has left it when the model has one step and the code makes two calls.
- **The guard.** Write where it sits and what it covers. The code has left it when the guard covers less than the rule, or runs earlier than the effect.
- **The premises.** Write each one with the name of whoever supports it: the job that has to run, what a provider promises, how long it remembers a request key. The code has left it when that job, provider or configuration changed.
- **The record.** Write where the check record and the kept traces are, what was left out, and what opens the check again. The code has left it when it does something that the model doesn't mention, or when a fix has a regression test and no new check.
- **In a patch,** name the steps, writers and properties that change. When behavior changes, the specification and its check come before the code.
