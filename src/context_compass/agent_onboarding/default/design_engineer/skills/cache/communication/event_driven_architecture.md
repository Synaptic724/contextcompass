# Event-driven architecture: docs version

Purpose
- Keep the list of events and of who reacts to each one true, because the code doesn't show it

Use it when
- A part publishes or handles events, or a ticket adds, changes or removes one
- You compare code that uses events with its design
- The ticket names `event_driven` too. Then keep one table: the rows of `cache/contracts/event_driven.md`, with what only this page asks for: the key, how long an event is kept, and how late a consumer may be

What to write down, and what shows that the code has left it
- Write one row for each event in `src_architecture`, because events cross the parts: its name, the part that publishes it, what has happened, its key, what it never carries, how long it is kept, and who reacts. Add its schema version, and which older ones can still be in the event log
- Write one row for each consumer: its reaction, what it does with a repeat, an older event and an unknown schema version, how late it may be, and what people see when it is later
- For a process of several steps, write who owns it, its states, and where a person sees what is stuck
- In a patch, name every reader of the event, the order in which the readers and the writer move, and the result that will show it worked. "Nothing is waiting" isn't such a result. A consumer can have read everything while its real work fails
- Compare the handlers that are registered in the code with the design, in both directions. Do the same with the events that are published
- The code has left the design when:
  - a handler or a published event isn't in the design, or one in the design has no handler or no publisher left
  - a consumer reads a field that the contract doesn't promise
  - the change is saved in one step and the event is published in another
  - a handler adds or sends something without a check for repeats
  - two different consumers use the same group name
  - nothing measures a delay that the design sets, or the list of events set aside grows and nobody reads it
- Your rows say what the code does now. When that differs from the design, don't edit the difference away. When the design is right and the code breaks it, it's a defect for the project manager. When the design doesn't fit, or nobody can say which side is right, it's a pushback
