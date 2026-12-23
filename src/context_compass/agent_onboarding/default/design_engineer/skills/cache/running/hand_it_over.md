# Handing it over: docs version

Purpose
- Write "Running It" in `src_architecture.md` (the runbook) so that somebody who has never seen the code can act on it.

Use it when
- Somebody else is going to run the software.
- Whoever runs it still has to ask the builders.
- "Running It" gets a new alarm, or a known fault.

What to write down, and what shows that the code has left it
- For each alarm and each known fault: how to recognize it, the first step or the safe way around, what comes next, and how to see that it worked. When there is nothing to do, say that too.
- For each step that changes the live system: whose yes it takes.
- How to find one case, and who handles the cases from before the handover.
- For each supplier: the hours in which they answer, and when somebody last got through. Names, phone numbers and accounts stay in the private folder. Say that they are there.
- Until when going back is safe, and what to do after that.
- The version and the settings with which somebody tried these steps.
- Whole commands, and what they answer when all is well. Leave out "as usual", and everything else that only the builders understand.
- In a public repository, a fault that somebody could use doesn't stand here. Tell the owner and the project manager.
- The code has left it when a step fails in the test place, when an alarm has no entry or an entry has no alarm, or when it names a job, a setting or an address that is gone.
- It wasn't complete when somebody had to ask during the rehearsal. Add the answer, and let them try again.
