# Component-based design: planning version

Purpose
- Order the work so that promises settle before the parts that rely on them.

Use it when
- A piece adds, changes or replaces a component or an interface.

What it changes in cutting, ordering and starting the work
- Start with one thin path through real components.
- Cut along components. An interface and its contract suite come before the pieces that use them.
- A change that breaks the users of an interface takes three pieces: add the new form, move each user, remove the old form. The last one waits for proof that nobody uses it. One piece is enough only when both sides ship together and nothing old lives on.
- Plan a swap for a quiet time, if there is one.
- Not ready: a promise is open, or the owner hasn't said what to do with uncertain work.
