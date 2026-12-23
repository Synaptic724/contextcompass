# Roles and rights: docs version

Purpose
- Keep a true list of the rights, of the one rule that decides, and of every way that uses it.

Use it when
- A patch adds a right, a role, or a way to give one.
- A patch adds a list, a search, a total, an export or a report over records that not everybody may see.
- Staff can act for a customer, or that changes.

What to write down, and what shows that the code has left it
- **The rule that decides,** in one place: its name, and what it reads. The code has left it when a role name stands in a page or a query, or when a second rule decides about the same records.
- **Every way to these records,** and that it uses the rule: page, list, search, total, export, report, interface, job, link. The code has left it when a list is filtered after it was read, or when an export has a query of its own.
- **Which rights there are,** each with a sentence that says what it opens. The design has the table of who holds them. The code has left it when a right isn't in that table, or when a role holds "everything".
- **Where a right is kept on the way, and for how long:** session, token, memory, stored answer. The code has left it when that takes longer than the design allows.
- **How staff act for a customer:** what is open to them, when it ends, and which log has both names. The code has left it when one way in, often the interface, logs only the customer.
- **In "Running It":** how to see who may do what, how to take a right away, and how to end open sessions.
