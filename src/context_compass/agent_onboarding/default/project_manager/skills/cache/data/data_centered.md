# Data-centered design: planning version

Purpose
- Cut work on imports, exports, reports and event handlers where their data allows it.

Use it when
- A design entry or a ticket names data-centered design or Jackson Structured Programming (JSP).

What it changes in cutting, ordering and starting the work
- A piece is ready when the owner of each stream has agreed to its structure, with its empty groups and odd records.
- Cut between programs, where a stream joins them. Each program can be built and checked alone. When nobody can use its output yet, it's enabling work.
- Don't cut one program into "read", "compute" and "report". The groups get lost between those pieces.
- A change that looks like one more column can need a sort and another program. Ask the architect before you size it.
