<!-- Structure only: no hostnames, passwords or other private details. Use the name of a private detail, never its value. -->

# {{System or capability}}: high-level design

*Copy this file and replace the prompts. Delete these instructions. Write for the people who must agree on the system's boundaries and trade-offs. A link to a maintained record can replace repeated detail. Keep the reason beside each consequential choice. If a governing contract requires a section, explain any inapplicability there.*

**Signed off:** {{Not yet: this is a draft. Or the version, the day, and the ticket with the owner's yes. Name each section that came later and is still a draft.}}

## For the owner

{{One page, in the owner's words. What is it for, and who gets something out of it? What do they get first? What does it promise, and what will it never do? What does it run on, what does that cost each month, and who looks after it? Is there a day that somebody counts on, or a limit on money? Once there is a plan, its ticket has the days, and this page doesn't repeat them. What does the owner still have to answer? This page is what they sign off. The rest says how that is kept.}}

| Document control | Value |
| --- | --- |
| Identity and scope | {{Stable identifier, revision, effective boundary, change or release}} |
| Status | {{Draft, signed off or superseded}} |
| Prepared and maintained by | {{Authors and the person or role responsible for keeping it current}} |
| Decision authority | {{Who decides each affected business promise, technical constraint and exception}} |
| Decision record | {{Decision, date, exact revision, scope, conditions and link. Leave pending if unresolved.}} |
| History and dependencies | {{Predecessor, successor if any, governing brief, linked designs and versions}} |

**Decision requested:** {{One sentence a decision maker can answer. What would change for a user?}}

**Where to start:** {{Name the one diagram, scenario or section a developer or operator should read first and the affected detailed design.}}

## 1. Outcome and limits

{{Explain the problem in the user's terms. Describe current behavior and its evidence, if any. Distinguish the proposed outcome from what already exists. State scope, exclusions, people affected, disputed terms and assumptions that might reverse the choice.}}

{{What should change, what is the number today, and how does somebody count it the same way later? Say which cases count, over which period, and who counts them. If nobody has counted yet, say when that happens. It has to be before anything changes.}}

| Source or requirement | Who relies on it | Observable outcome or constraint | What remains open and who decides |
| --- | --- | --- | --- |
| {{Reference at a revision}} | {{User, operator or dependent team}} | {{Success and a meaningful refusal or limit}} | {{Nothing, or its line under "Open questions" at the end of src_architecture_design.md}} |

## 2. Architecture drivers

{{Rank the few constraints that change the structure. Identify the cost of failing one and what takes priority when two compete. Include any owner-pinned method, architecture or pattern, its scope and permitted exceptions. Keep a recommendation distinct from a binding choice.}}

| Driver | Conditions and stimulus | Response and measure | Source and status |
| --- | --- | --- | --- |
| {{Quality or business requirement}} | {{Environment, workload or failure}} | {{Observable result, units, time window, population and threshold}} | {{Agreed, proposed or unknown. Who validates it?}} |

## 3. Context and structure

{{Name the system boundary, the people and external systems that cross it and the information exchanged. Show one context view and expand only the parts that affect a decision. Give diagrams a title, scope, key and labelled arrows. Distinguish a responsibility inside an application from a separately deployed process.}}

| Part or external dependency | Responsible for | Allowed interaction and information | Must leave to someone else |
| --- | --- | --- | --- |
| {{Stable name}} | {{State or rule it owns}} | {{Direction, purpose, protocol or named contract}} | {{Forbidden shortcut or explicit boundary}} |

{{For distribution or infrastructure decisions, show where the parts run, trust and failure boundaries, environment differences and shared capacity. Link the evidence for any assumed capability.}}

## 4. Alternatives and decisions

{{Compare the simplest credible approach and the proposed design under the same conditions. Include continuing the current process if realistic. Link the full decision record if one exists.}}

| Question | Alternatives and trade-off | Choice, reason and consequence | What would reverse it? |
| --- | --- | --- | --- |
| {{Consequential choice}} | {{Name what each gains and gives up}} | {{Proposed or accepted, by whom and within what scope}} | {{Observable change or missing fact}} |

### Architecture and methods

{{Name what the owner chose for the whole system, also when it is the plain way. The entry of each part repeats what holds for it, because developers only see the entry and the ticket. An exception stands there, too.}}

| Question | Chosen, with its category | What it gives and costs here | Goes together with | What would change it |
| --- | --- | --- | --- | --- |
| {{What ships on its own? What may the rules depend on? Where does a rule live?}} | {{Such as `deployment/modular_monolith`}} | {{The reason in this system}} | {{Such as `code/vertical_slices`}} | {{Observable change or missing fact}} |

## 5. Runtime behavior and information

{{Follow one user action across the parts. Name where the result becomes durable, what the user observes and how to recover if the answer is lost. Trace a refusal or failure through the same boundary. If timing matters, identify which clock and event determine the result.}}

| Scenario | Sequence and decision owner | Required outcome | Prohibited effect and recovery |
| --- | --- | --- | --- |
| {{Ordinary path}} | {{Ordered interactions and commit point}} | {{User-visible and durable result}} | {{What must not happen}} |
| {{One relevant fact changes}} | {{Which decision changes first?}} | {{Different result or explicit unknown}} | {{Safe fallback, retry or hold}} |

{{Describe the source of truth, data movement, access, retention and disposal. Identify the safeguards that cross parts. Link detailed schemas, state transitions, interaction design and interface agreements where needed.}}

## 6. Delivery and operation

{{What is it built with, and where does it run? What does that cost each month? Who looks after it, and when can they be reached? How long may it be down, and how much may be lost? What has to be in it on the first day, and when does the old way stop?}}

{{For a library that others install, write this instead: What does it run on, and what does everybody have to install for it? How long does an old form stay, and who answers when somebody's extension breaks?}}

{{Explain coexistence with existing users, clients, data and work already in progress. Show migration order, verification signals and who can authorize exposure. Distinguish stopping new work, handling in-flight work and reversing a change. Name the operator, dependencies and recovery limits.}}

| Risk or dependency | How to tell | Response and owner | Residual uncertainty |
| --- | --- | --- | --- |
| {{Specific failure or unconfirmed capability}} | {{Signal, source and decision threshold}} | {{Containment and recovery route}} | {{What it leaves unresolved}} |

## 7. Verification and continuation

| Promise or decision | Owner and linked detailed design | Evidence needed and where to find it | Reopen when |
| --- | --- | --- | --- |
| {{Reference from above}} | {{Responsible part, revision and section}} | {{Test, review or observation. Distinguish planned from observed.}} | {{Condition that changes the decision}} |

**Next handoff:** {{State which work can proceed, what is held, the next reader, the applicable sections and the decision that would unblock the rest. Keep execution status on the work record.}}

**Revision history:** {{Date, revision, reason, affected promises, review outcome and links to superseding decisions. Preserve earlier decisions and their effective scope.}}
