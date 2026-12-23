# Event-driven design: planning version

Purpose
- Cut event work into pieces that don't wait for each other.

Use it when
- Several parts react to one event.
- A piece adds or changes an event that other parts read.

What it changes in cutting, ordering and starting the work
- The event comes first: its meaning, owner and fields are agreed. After that, each consumer (a part that reacts) can be its own piece.
- Steps that one part coordinates depend on each other. Don't plan them as separate reactions.
- When an event changes by more than a new optional field, take the order from the design. Receivers learn a new format before senders use it, unless the old one goes out beside it. The old one goes when no consumer reads it.
- A channel is emptied before it is removed.
