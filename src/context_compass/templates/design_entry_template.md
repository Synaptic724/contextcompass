<!-- One entry for each part, in system_docs/design/src_components_design.md, under "## C3 Components Catalog".
The heading is the name that the part has in the context docs: that name is the link between the two. Their index has it, or the design engineer tells you.
When every part is a service that is released alone, the heading is "### Service: <name>", and its own parts follow below it.
Say what must stay true. Leave out files, classes and lines, because those belong in the context doc.
Keep it to a page. What needs more goes where the line "Details" says. Structure only: no hostnames, passwords or other private details.
Afterwards, rebuild the index:
python context_compass/tools/system_documents/index_document.py --doc context_compass/system_docs/design/src_components_design.md -->

### Component: <name>

- **Signed off:** <the day, and the ticket with the owner's yes. For a line that changed later, its own day and ticket too. Or: not yet, this is a draft>
- **Job:** <what it does, and what it must not do>
- **Promises:** <what whoever uses it can count on>
- **What people see:** <when there's nothing yet, while it's still working, and when it fails. What is still owed then>
- **Always holds:** <what must be true at every moment, whoever changes the data. Who else changes it>
- **Used by, and uses:** <who may use it, what it may use, and what it must use, such as the access log. What isn't listed is forbidden>
- **How we'll know:** <each promise by name. Its check and the expected results are in tests_components_design.md>
- **State:** <built; or "not built yet", and which promise; or a known difference, with its ticket once there is one>
- **Made with:** <each method and structure that this part uses, with its category, such as `dependencies/hexagonal`, and any fixed pattern with the promise it keeps>
- **Details:** <where the contracts, events, use cases, tables of states and the word list are, such as "sdd_billing.md, section 3", or none>
- **Why:** <where the reason is written, such as "hld.md, section 4", or the ticket with the owner's answer. What the architect has settled alone has its name and the day>
- **Still open:** <what nobody has decided, who can, which piece or day needs the answer, and what holds until then. Or nothing>

A line that no plan could ever break says nothing. Take it out, or make it sharper.
