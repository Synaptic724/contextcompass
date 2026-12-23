# Formal specification: planning version

Purpose
- Put the check of a critical rule before the code that depends on it.

Use it when
- A design entry or a ticket names a property to check, a model or a proof

What it changes in cutting, ordering and starting the work
- The model and its check are a piece of their own, before the pieces that build that part.
- That piece is ready when the owner has fixed the words of the rule, and the architect the steps.
- The building ticket carries the check record and the failing traces. They become its tests.
- Every premise about an outside service gets a name, and an answer before code relies on it.
- Later changes to a step, a writer or a retry go through the model first, even small fixes.
- A failed check is a useful result. Only the owner may weaken the rule.
