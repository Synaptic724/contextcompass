# Vertical slices: docs version

Purpose
- Keep two lists true: who writes which data, and what the slices share, why and by whom.

Use it when
- The design entry or the ticket names vertical slices, and a change adds, splits, merges or removes a slice
- A change touches shared code, the fields of an event, or a fact that several slices write

What to write down, and what shows that the code has left it
- **Who writes which data** (the writer table). For each fact: every slice, job and script that changes it, and the guard or the shared rule that protects it. A guard checks and writes in one step. For protected data, also every reader. The code has left it when a statement changes the fact without either. Or when a listed writer never uses them: it writes around them, or the list is old.
- **What is shared** (the shared register). For each thing: who uses it, why, who decides its meaning, and who keeps it. For an event: its name, its fields, who writes it and who receives it. The code has left it when a shared module isn't on the list, when nobody can name its owner, or when it imports a slice.
- **What stays apart on purpose, and why.** The code has left it when the two have become one constant or one function.
- **The slices.** One line for each: the request, command or query, and its channels. The code has left it when a slice imports or calls another one, or when one handler has a branch for every intent. Folder names prove nothing.
- **What imports don't show.** Search by name for SQL in strings, protected columns, event fields, and programs outside the code tree that connect to the database.
- **When to look.** The first two lists go stale first. With every new slice, ask which facts it writes, and which shared rules it must call.
