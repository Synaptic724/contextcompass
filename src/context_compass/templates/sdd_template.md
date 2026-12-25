<!-- Structure only: no hostnames, passwords or other private details. Use the name of a private detail, never its value. -->

# {{Software item or capability}}: software design description

*Copy this file and replace the prompts. Delete these instructions. Use the project's full name for SDD. A unit can be a module, object, function or service with a clear responsibility. Repeat a section per meaningful contract, not per source file. Keep conditional topics only when relevant or explain their exclusion if your project requires them.*

**Signed off:** {{Not yet: this is a draft. Or the version, the day, and the ticket with the owner's yes. Name each section that came later and is still a draft.}}

**Built:** {{Nothing yet. Or which sections, with the day and the commit of the code. Until all of it is built, this file lies in the folder of its design patch, and what this line doesn't name is only planned. After that, it lies in system_docs/design/.}}

| Document control | Value |
| --- | --- |
| Identity | {{Document identifier, revision, software item, applicable release or configuration}} |
| Status and authority | {{Draft, signed off or superseded. Author, maintainer, reviewers and who accepts each change.}} |
| Effective decision | {{Exact agreed revision, decision date, conditions and evidence, or the outstanding question}} |
| Upstream design | {{Versioned HLD and applicable sections, or the architectural decisions recorded below}} |
| Related material | {{Requirements, glossary, interface contracts, decisions, predecessor, amendments and test design}} |

**For the developer and the design engineer:** {{What result must be preserved? Name the affected units, exact contract and test sections, what remains free to choose and when to stop for design input.}}

## 1. Scope and architectural basis

{{Identify affected users, software boundaries, dependencies, constraints and non-goals. What was promised before this change? What is proposed? Which decisions or owner pins constrain the solution? If used alone, include the external context, main parts, dependencies, deployment, quality goals, options and reasons here. Where another document owns a fact, point to its exact revision and state only the consequence for this software.}}

| Requirement or decision | Allocated unit and responsibility | Invariant or guarantee | Verification reference |
| --- | --- | --- | --- |
| {{Stable source reference}} | {{Unit and accountable party}} | {{Condition that must hold even on failure}} | {{Check ID in §7}} |

## 2. Units and collaboration

{{Show which unit may read, decide, change or publish each fact. Identify the path from entry to durable effect. Explain the design choices, alternatives rejected and dependencies permitted. Use a diagram or decision table when it makes order, ownership or control clearer than prose.}}

| Unit | Inputs and preconditions | Result, effect and dependencies | Failure responsibility |
| --- | --- | --- | --- |
| {{Name and boundary}} | {{What must already be true?}} | {{Output, writes, downstream calls and forbidden access}} | {{Who detects, reports and repairs?}} |

## 3. Interface contracts

### {{Operation or event name and version}}

- **Caller and provider:** {{Who invokes it, how identity and scope are established, and which checks must be repeated at use.}}
- **Input:** {{Types, units, allowed range, required and optional fields, omissions, defaults, time basis and version rules. Link a canonical schema where available.}}
- **Success:** {{Response, generated identifiers, exact durable effect and what is still pending.}}
- **Refusal and uncertainty:** {{Distinguish invalid input, unauthorized use, conflict, temporary failure, timeout after a possible commit and retry behavior.}}
- **Compatibility:** {{How older callers, stored records, delayed events and unknown fields behave during a change.}}
- **Contrasting examples:** {{Give one concrete input and expected result. Change one relevant fact. Show the new result and any effects that must remain absent.}}

## 4. State and data

| Record or value | Owner and identity | Validity, lifecycle and permitted use | Integrity and retention |
| --- | --- | --- | --- |
| {{Named record, field or message}} | {{Key, version and source of truth}} | {{Shape, constraints, access, time and status}} | {{Uniqueness, retention, expiry, disposal or migration}} |

| Prior state | Event and guard | Atomic changes and new state | Failure or repeated event |
| --- | --- | --- | --- |
| {{State}} | {{What can race or become stale?}} | {{What must change together?}} | {{Observable result and recovery}} |

## 5. Critical behavior

{{Explain decision order and reasoning for the risky parts. Use a decision table, state diagram, sequence or pseudocode where useful. Identify which information must be current at the write, when side effects become visible, how retries and duplicates are distinguished, and what happens after a crash. Give a counterexample that a plausible shortcut would mishandle. Leave ordinary implementation details to the developer.}}

## 6. Operational constraints and evolution

{{Allocate applicable quality targets to units. Explain data exposure, monitoring, capacity, back-pressure, recovery and handover. Give concrete thresholds or identify who must supply them. Cover deployment ordering, rollback, compatibility of existing work and how to detect an incomplete transition. Link external operational procedures.}}

## 7. Verification and traceability

| Check | Source and unit | Setup, stimulus and observation point | Expected result and forbidden effect | Run evidence |
| --- | --- | --- | --- | --- |
| {{Stable ID}} | {{Requirement and responsible unit}} | {{How to distinguish a working design from a plausible failure}} | {{What to observe, including effects that must be absent}} | {{Planned, unrun, failed or verified. Link the exact candidate and environment when available.}} |

{{Read the table in both directions. Can a reader find the check for every promise and explain the reason for each consequential check? Mark any gap. Link implementation or test records separately when they exist.}}

## 8. Decisions and amendments

| Question or proposed change | Affected decisions, units and outstanding work | Owner and next evidence | Disposition and effective revision |
| --- | --- | --- | --- |
| {{What might change?}} | {{Who depends on the old rule?}} | {{Who decides and what could reverse the answer?}} | {{Hold, revise, reject or accept with a link. Preserve the prior scope.}} |

**Handoff after interruption:** {{Point to the last accepted design, current proposal, known implementation revision, missing proof and responsible next reader. Link the live assignment rather than copying a changing work log.}}
