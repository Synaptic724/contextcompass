# Many customers in one system: docs version

Purpose
- Keep a true list of every place where customers' data goes, and of what keeps them apart there.

Use it when
- Several customers share the system, and a patch adds a table, a job, a stored answer, a file, a search, a message or a report.
- A customer gets a database of their own, moves, is put back, or leaves.

What to write down, and what shows that the code has left it
- **Every place that holds data of customers,** with what keeps them apart there. The code has left it when a new place has no line, or when a key lacks the customer.
- **Where the customer is settled,** and how it goes along to jobs and messages. The code has left it when a customer's number from a request, a header or a form goes straight into a query.
- **Both layers:** the condition in the code, and the rights of the database behind it. Name the role that the program signs in with. The code has left it when that role owns the tables or skips the row rules, or when a table, a view or a report goes around them.
- **The tables that all customers share,** and who writes them. The code has left it when a table is neither on that list nor has a customer.
- **Every way across all customers,** with its right and its log. The code has left it when a page for a customer uses one.
- **In "Running It":** where each customer's data is, how to put back, move and delete one of them, how long each took in the last trial, and the limit of each customer.
