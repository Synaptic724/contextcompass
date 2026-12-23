# Structured analysis and design: docs version

Purpose
- Keep the model of what the system must do and the docs about the code in step, and see when the code has left the model.

Use it when
- A design entry or a ticket names structured analysis and design.
- The design has data-flow diagrams, a data dictionary or process specifications, and you write a patch or compare the code with it.

What to write down, and what shows that the code has left it
- **In `src_architecture`:** which program or job carries out which numbered processes, the stores that it uses, and the outside services.
- **In `src_components`:** each module's purpose in one sentence, what it calls, what goes in and out of each call, and the number of the specification that it carries out. Use the dictionary's names.
- **For each rule that must always hold:** the one module that writes each store it mentions, and what makes the rule hold when two requests arrive together.
- **In a patch:** first the highest layer that the change touches. That is the rules, the way of working, or only the program. Then every flow, entry and specification that changes with it.
- **Values that are still open** stay open. Copy them as they are.
- **The code has left the model when:**
  - data goes to an outside party, and the context diagram has no flow for it. Report this first
  - a stored field has no entry in the dictionary, or an entry has no field
  - a second module writes a store that carries a rule
  - the code has a branch, a limit or a refusal that no specification mentions
  - a combination in a decision table ends in another action
  - a function takes a switch, or modules share data that the docs don't name
- **It hasn't left the model when:**
  - modules don't match the processes one to one
  - a job that two processes share is one module
  - only the technology changed, and every specification still holds
