# Structured analysis and design: planning version

Purpose
- Start building where the rules are settled, while the rest of the model is still open.

Use it when
- A design entry or a ticket names structured analysis and design.

What it changes in cutting, ordering and starting the work
- No piece starts before the purpose, the context diagram and the event list agree.
- One event with its response is a natural piece. Give a module that two events share to one piece, or it gets built twice.
- A piece is ready when its specifications are approved and hold no open value. Put their numbers on the ticket. Open values go to the architect, who asks the owner.
- Building can start while other specifications are open, unless `required_before_code` is `whole`.
- A new outside party reaches every level. Plan that design work first.
