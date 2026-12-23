# Data-centered design: docs version

Purpose
- Keep the docs about stream programs true, and see when the code has left the structure of its data.

Use it when
- A design entry or a ticket names data-centered design or Jackson Structured Programming (JSP).
- You write a patch for an import, an export, a report or an event handler, or you compare one with its design.

What to write down, and what shows that the code has left it
- **The network,** in `src_architecture`: each program, the streams between them, and how they run. That is in phases, with a queue, one inside the other, or with saved state.
- **Each stream:** its owner, its structure, the groups that can be empty, and what happens to a record that fits nowhere.
- **Each program,** in `src_components`: the structure that it carries out, each clash with its decision, and what a rerun does with the earlier output. The structure matters most for code with saved state, because that code no longer shows its structure. List the places where it can wait.
- **Output that waits.** Say when a group's output is held until its last record. Otherwise someone takes it for a mistake.
- **Normal states,** such as "no scan yet". Otherwise someone takes them for a bug.
- **In a patch:** the old structure and the new one, side by side, and the components that change. Say what happens to state that was saved before.
- **To compare,** draw the structure that the code implies. A loop is an iteration. An `if` on the kind of record is a selection. Put it beside the stream's structure.
- **The code has left it when:**
  - the loops nest less deeply than the groups
  - a `previous` key or a `first_time` flag appears, or closing code is repeated after a loop
  - one loop tests two kinds of group boundary
  - something leaves a group before the record that decides about it
  - odd records vanish, and no branch counts or refuses them
- **It hasn't left it when:**
  - a key is the condition of the group's own loop
  - "has the key changed?" is in code with saved state, and the docs show the structure
  - only the way that the programs run has changed. Update `src_architecture`
