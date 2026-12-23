# Threat modeling: docs version

Purpose
- Keep the record true of what is protected, who decides and what leaves the system, and notice when the code goes around it.

Use it when
- A change adds or moves a role, an outside service, an account, a message, a log, an export or a copy
- You compare a part with protected data or protected actions with its design entry

What to write down, and what shows that the code has left it
- **The deciding part.** Write which part decides each protected change, and every route that leads to it. The code has left it when a handler, a job, an import or a script makes that change itself.
- **Who may do it, for which task.** Write the task and the relationship, not only the role. The code has left it when it asks only for a role, or checks only in the browser. What to write about all the rights together is in `cache/access/roles_and_rights.md`.
- **Each crossing.** Write which data goes in which direction, what the receiver may rely on and what it checks. The code has left it when a valid message from outside counts as permission.
- **What leaves.** Write the exact fields for each outside service, log, export and backup, and who can read them there. The code has left it when a message is built from the whole record, or when a new field or copy appears.
- **What enforces it.** Write whether it is a check on the server, an account with its own grants, or only a module boundary. The code has left it when a job can do more than the design gives it. Imports can't show that. Look at what the account can do.
- **The unclear cases.** Write what happens with stale proof, a repeat, an outage, and an access record that can't be stored. The code has left it when it carries on.
- **What is open or accepted.** Write who has to answer, or who accepted the risk, and what opens it again. The code has left it when it treats an open claim about a provider as a fact.
- **In a patch,** name the flows, fields, accounts and copies that change. Call an account by its job, never by its real name. A fix that restores an agreed rule needs no new decision. A changed rule goes to the architect and the owner first.
- **Keep planned, agreed and observed apart.** Give each observation its revision.
