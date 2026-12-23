# Serverless: docs version

Purpose
- Record the triggers, limits and permissions that are really in force, so that the documents describe the running system and not only its code.

Use it when
- A part runs on functions, or a trigger, a limit or a permission of one changes.
- The code has a handler, and nobody has written down what calls it.

What to write down, and what shows that the code has left it
- **Read the live settings.** The code of a handler doesn't show what calls it, how often, or with which rights. Write the deployed version beside each fact.
- **Triggers.** Write what each one points to, what an acknowledgment confirms, who retries and for how long, the order, the batch size, the age limit, and where failed work goes. The system has left the design when two layers retry the same effect, or when an input is acknowledged before its outcome, or the work for it, is saved.
- **Limits.** Write the time limit, the items in a run, the limit on parallel functions, warm capacity, and the connections that the functions may use. The system has left the design when they can take the share of the main application.
- **Permissions.** Write the identity of each function, and what it may read and change. The system has left the design when an identity can do more than its part needs, or when a function runs under the identity of the main application.
- **Saved work.** Write where the work, its tries and its receipts are kept. List every writer of the same records, also repair scripts, scheduled imports and older versions that still run. The system has left the design when a list or a lock in memory decides something, or when one writer goes around the rule.
- **Data.** Write which fields may appear in inputs, logs, workflow history and failure stores, and how long each keeps them. Personal data in any of them is a break. So is a provider's whole message or error text in a log or a failure store.
- **Outcome.** Write how overdue work is noticed. Green runs beside old open work show a break.
- A difference stays a difference until the system or the agreed design has changed.
