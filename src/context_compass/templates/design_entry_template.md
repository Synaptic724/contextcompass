<!-- One entry for each part, in system_docs/design/src_components_design.md, under "## C3 Components Catalog".
It begins in a patch, as a draft (component_design_patch_template.md). It comes in here once it's signed off and built, so nothing here is a plan.
The heading is the name that the part has in the context docs: that name is the link between the two. Their index has it, or the design engineer tells you.
When every part is a service that is released alone, the heading is "### Service: <name>", and its own parts follow below it.
Say what must stay true. Leave out files, classes and lines, because those belong in the context doc.
Keep it to a page. What needs more goes where the line "Details" says. Structure only: no hostnames, passwords or other private details.
Afterwards, rebuild the index:
python context_compass/tools/system_documents/index_document.py --doc context_compass/system_docs/design/src_components_design.md -->

### Component: <name>

- **Signed off:** <the day, and the ticket with the owner's yes. For a line that changed later, its own day and ticket too>
- **Job:** <what it does, and what it must not do>
- **Promises:** <what whoever uses it can count on>
- **What people see:** <when there's nothing yet, while it's still working, and when it fails. What is still owed then>
- **Always holds:** <what must be true at every moment, whoever changes the data. Who else changes it>
- **Used by, and uses:** <who may use it, what it may use, and what it must use, such as the access log. What isn't listed is forbidden>
- **How we'll know:** <each promise by name. Its check and the expected results are in tests_components_design.md>
- **Known differences:** <where the code breaks a line of this entry today, each with its ticket once there is one. Or none>
- **Made with:** <each method and structure that this part uses, also what holds for the whole system, with its category, such as `dependencies/hexagonal`, and any fixed pattern with the promise it keeps>
- **Details:** <where the contracts, events, use cases, tables of states and the word list are, such as "sdd_billing.md, section 3", or none>
- **Why:** <where the reason is written, such as "hld.md, section 4", or the ticket with the owner's answer. What the architect has settled alone has its name and the day>

A line that no plan could ever break says nothing. Take it out, or make it sharper.
