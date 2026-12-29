# staleness_protocol

Purpose
- Say what to do when an architecture, component, test or graph document is wrong, old or missing.
- You read these documents. The `design_engineer` role keeps them.

Use it when
- A document and the code disagree, or a part has no entry.
- Your change makes a line in one of them untrue.

What to do
1. Go by the code. It's what runs.
2. Don't edit the document, its index or a patch, and don't write a new one.
3. Write one line on the ticket for each place, under `Docs to update`:
   `<document>, <section>: says <what it says>. The code does <what it does>, in <path:Symbol>, since <commit>`
   For your own change, go through the sections about the parts that you touched, and list every line that isn't true any more.
4. Tell whoever keeps the documents. When a design engineer is there, hand over the ticket. When nobody has that role, tell the
   user which documents are out of date, and what that means for the next change.
5. Go on with your work. A wrong document doesn't hold you up, because the code answers.

Before a change that needs a patch
- `patch_framework_gating.md` says when. When the patch is missing and there is no design engineer, ask the user once: get one
  first, or go on without a patch? Write the answer on the ticket.

Docstrings and comments are different
- They're part of the code, and they're yours. When one is wrong in code that you touch, correct it.

References
- `agent_onboarding/default/general/skills/unknowns_gate_reference.md`
- `agent_onboarding/default/engineer/skills/context_protocol.md`
