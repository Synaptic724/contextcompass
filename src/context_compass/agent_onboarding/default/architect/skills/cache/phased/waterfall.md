# Waterfall: design version

Purpose
- Agree on a design that others can rely on before the work is finished.

Use it when
- The work runs in phases, and each version gets approved.
- The config or the ticket names waterfall.

What changes for you
- Give every requirement a name, a limit case and a check. If "under 150" leaves exactly 150 open, code and tests may choose differently.
- Say what must not happen, and what is left out.
- Keep products and mechanisms out of the requirements. They fix the design too early.
- Name the riskiest assumption, and have a developer try it before the design is approved. First write down what each result would change. If nothing would, skip the trial. The project manager opens the ticket for it.
- Name the part that meets each requirement, what it relies on, and what happens when it fails.
- Settle what others build around. If two builders would assume different things about something that users or a supplier can see, the design decides. The inside of a part can stay open.
- The numbered requirements stand in sections 1 and 2 of the HLD, with a version of their own. When a trial changes what users get, they need a new one.
- Number each version, and get the owner's yes before others rely on it: first for the requirements, then for the design. The yes at the design gate signs off the HLD, each SDD and each file of the design patch, so the gate's ticket names every one of them.
- In a developer's plan, look for behavior that no requirement asks for.
- Go back to the first decision that turned out false, not to the start.
