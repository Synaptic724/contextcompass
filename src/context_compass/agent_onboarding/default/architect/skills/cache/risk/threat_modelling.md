# Threat modeling: design version

Purpose
- Find where a design trusts something that nobody has checked, while the design can still change, and settle each finding with the owner.

Use it when
- A change adds a crossing where control, authority or proof changes: an outside service, a new role, a new channel, a new copy of data
- A message from outside can change something, and it isn't clear whose decision it stands for
- Personal or sensitive data goes somewhere new: a provider, a log, an export, a backup
- An action is hard to undo, and more than one route leads to it
- An incident happened, or a provider's terms changed
- The owner names threat modeling, STRIDE, attack trees, LINDDUN or ASVS, or the `risk` setting locks it

## Don't use it when
- **The part is familiar and stable, and nothing new crosses a boundary.** A security baseline is enough: authorization on the server, restrictive defaults, supported dependencies, a focused review, and tests of the permissions and the error cases. This is a strong alternative, because it stays close to the running code and leaves no second document to maintain. It stops being enough when a new role, sensitive field, export, log destination or integration makes a claim that the baseline can't settle.
- **It is a short-lived local prototype** with made-up data, no production credentials and no outside connections. Agree on which data is allowed, and keep a few permission checks. Start when real people, real data or an outside connection arrive.
- **The agreed rule is clear and the code breaks it.** That is a repair with a regression test. The model stays as it is.
- **The doubt is about the order of events,** such as two writers or a late reply. A threat list and an attack tree don't show order. Use a state model or a formal specification.
- **Nobody will keep it current.** A stale diagram convinces reviewers while they miss the real change.

## Ask first

| Ask the owner | What the answer decides |
| --- | --- |
| What could somebody see, change or stop here that would really hurt a person or the business? Can it be undone? | What has to be protected, and which findings come first |
| Who may see this, and for which task? | Access by task and relationship. "Staff" is not an answer yet |
| When this message comes in, whose decision is it? What if the phone or the inbox is shared? | Whether the channel may carry an action at all, and what proof it needs |
| What should happen when we can't tell? | The refusal, and the other way to finish |
| What has to happen at once, and what must keep working when another part fails? | What may be degraded, and what has to wait |
| If the access record can't be written, should the access wait? | Whether protection or availability wins for this operation |
| What may people see on a locked screen or a shared device? Can they choose the channel, or stop it? | The wording, the choice of channel and the way to opt out |
| Which law, contract or policy applies? | How deep to go. An outside obligation can demand depth even from a small system. Don't guess it: write down who can answer |
| Who may accept a risk that remains? | Whose decision it is. It isn't yours |

Ask for each outside service: What can it prove to us, and how would we check that? What does it keep, who can read it there, and for how long? How often do its terms or its permissions change?

## What it costs
- **A second account of the system.** Somebody has to keep it true. Several views that overlap multiply that work.
- **Time.** A team can spend a week on every category while the urgent thing is one simple permission fix.
- **The controls themselves.** One central decision and a durable access record add work to every protected request. Have it measured. A read that waits for its record is also less available.
- **Friction.** Stronger proof of identity shuts out people who can't or won't sign in. The owner decides on this trade, not you.
- **Evidence from others.** What a provider keeps takes its contract to find out. Your tests can't show it.

Choose the depth by harm, uncertainty and rate of change. The size of the team only limits what you can do at once.

| Situation | Start with | Go deeper when |
| --- | --- | --- |
| A local prototype with made-up data | Rules for the allowed data, standard protections, a few permission checks | Real users, real data or an outside connection arrive |
| One ordinary service with familiar roles | A small sketch of the boundaries, the baseline, code review, focused tests | A new role, export, sensitive field or integration |
| Sensitive data, outside providers and frequent releases | A maintained data-flow diagram, STRIDE on the important flows, a LINDDUN pass on the personal data, a tree for one costly outcome, a short list of controls | A serious risk remains, an incident, a new obligation, or a supplier whose controls can't be checked |
| Many teams, shared dependencies, or rules that demand documented assurance | Related scopes, each with a named owner for its boundaries. Shared policies, and evidence that can be traced across teams | A decision that is hard to undo, or a matter of safety: a formal analysis of that one rule, and independent verification |

## How it shapes the parts
- **Take the data or the path away first.** A field that never leaves needs no control. Next comes a control. Then a supplier can do the work under a contract, but the harm to the owner's customers stays the owner's problem. Last, the owner accepts what remains.
- **Receiving isn't deciding.** The part that receives an outside message checks where it came from, and passes on a candidate. Another part checks the authority on its own current facts, and changes the state.
- **Give a part that sends data out a short list of fields, never the whole record.** Then a new sensitive field doesn't leave by accident.
- **Separate what needs different rights (least privilege).** A background job that runs as its own process with its own account can be limited. Modules inside one process are only held apart by review and structural checks. Schema changes and restores get their own, temporary rights.
- **Keep outside work off the main path.** Deferred messages get their own path with limited retries. Then an outage or a flood at a provider doesn't stop the main work.
- **Treat the access record as sensitive.** It shows whose data was looked at. It needs separate rights for writing and reading, and an end date.
- **New things start with nothing (secure defaults).** A new account has no rights. A new message template has the fewest fields. A new log destination needs a decision on who reads it and how long it stays.
- **Extracting a service gives a real boundary** and can narrow access. It also adds a network contract, a credential, a dependency that can be down, and more copies. One application with a separately restricted background process is the smaller option.

## Rules
Rules 1 to 14 have the same words in the developer's version. When you disagree, argue about these.

1. **Say for each crossing what the receiver may rely on, and what it still has to check.** This includes crossings inside one application.
2. **Where a message came from and what it may do are two separate checks.** A signature proves the provider. It doesn't prove a person's decision.
3. **One part decides each protected change, and every channel goes through it.** That includes jobs, imports and staff tools.
4. **Tie each action to the exact thing, version and person that it was issued for, and check it again at the moment of the change.** The thing may have changed since.
5. **Opening a link changes nothing. The change needs a deliberate confirmation.**
6. **Give access by task and relationship, not by role alone.** A valid member of staff can still have no reason to see this record.
7. **Send, store and log only the fields that the purpose needs.** Transport encryption doesn't limit what the receiver gets.
8. **When the proof is missing, stale or unclear, refuse, and give people another way to finish.** This is called failing closed. One operation can fail closed while another one, without protected data, keeps working.
9. **A repeated message makes no second change and no second event.**
10. **A module boundary is not isolation. Where the design depends on isolation, give the parts separate runtime identities and separate grants.** A runtime identity is the account that the running code uses.
11. **Two layers only count as two when they can fail separately.** This is the condition for defense in depth. Two functions that trust the same unchecked value fail together.
12. **A claim about an outside service stays open until there is evidence for it.** Accepting the risk doesn't supply the evidence.
13. **Every refused case has an allowed case next to it.** Otherwise a system that refuses everybody passes.
14. **Keep what is planned, what is agreed and what was observed apart.**
15. **Write each threat with its condition, its place and its harm.** "Spoofing" alone gives nobody anything to change.

When the settings lock threat modeling, four things have to be there: a named scope with the design version that you looked at, the assets and boundaries that matter, findings that are tied to real flows, and a record of how each one was handled and checked. The notation, the tools and the meetings may vary.

When the owner names a technique, do it fully:
- **STRIDE:** all six categories, with the scope of the pass written down. If a question finds nothing on a flow, say why and move on.
- **LINDDUN PRO:** the sender, the transfer and the receiver of every interaction in scope, with the mapping that led to each finding. The mapping has no row for a flow between two outside parties. Keep that flow in the picture as context.
- **ASVS:** the edition, the scope and the target level. Write each identifier with its edition, such as `v5.0.0-8.2.2`, because the number can mean something else in another release. A level is reached only when every requirement that applies, at that level and below, is met. Level 1 is a starting set, level 2 suits most applications, and level 3 is for the highest need. Give a reason for each exclusion. Checking a few requirements is fine, but then report only those. ASVS covers the application. What a supplier does inside, hosting and alerting need their own evidence.
- **The OWASP Top 10** helps to recognize kinds of risk. It is not a list of requirements, and a category's rank says nothing about this system.

## Steps
1. **Name the scope.** Say what has to be protected (the assets), who gets hurt and what was promised. Turn a broad promise into a question that somebody can reason about: "Can a valid message from the courier send the wrong parcel back?"
2. **Draw the flows** as a data-flow diagram (DFD): external entities, processes, data stores and data flows, with one arrow for each direction and the name of the data on it. Mark a trust boundary wherever control, authority or proof changes, also inside one application. Then trace the reply, every copy (logs, error reports, exports, backups), one failure and one repeat.
3. **Read each crossing as a claim.** Write next to it what the sender can prove and what the receiver has to check.
4. **Ask the six STRIDE questions** along each important interaction. Then walk around it: the jobs, stores and logs nearby.

| STRIDE | Ask | What gets missed |
| --- | --- | --- |
| Spoofing | Whose identity does this flow really establish? | A verified delivery proves the provider, not the person behind it |
| Tampering | Can the thing change between the proof and the decision? | An old link acts on a newer version |
| Repudiation | What could we show if somebody disputes this? | "A message arrived" is weaker than "this person decided". The record has to keep that limit |
| Information disclosure | What is in each copy, also at the provider and in error reports? | The sender passes on the whole record |
| Denial of service | What shares capacity with the main work? | Retries and incoming messages use the same resources |
| Elevation of privilege | Which running identity can do more than its job? | A job inherits the account of the whole application |

5. **Ask the privacy questions about normal use,** wherever personal data flows. A system can hurt people while it does exactly what was designed.

| LINDDUN | Ask |
| --- | --- |
| Linking | Can records or messages be connected to learn more about somebody, even without a name? |
| Identifying | Does it show who somebody is when the purpose doesn't need that? |
| Non-repudiation | Does a lasting record tie a person to something sensitive in a way that can hurt them? |
| Detecting | Can somebody tell that a person uses the service, just from a sender's name, a time or a preview? |
| Data disclosure | Is more collected, sent, kept or shared than the purpose needs? |
| Unawareness and unintervenability | Does the person know about it, and can they change or stop it? |
| Non-compliance | Could it break a law, a contract or a policy that applies? |

   LINDDUN GO is a quick first pass with a sketch and prompts, and people who aren't developers can join in. LINDDUN PRO goes through the interactions one by one. Use it when data passes through several stores or organizations and the answer has to be traceable. You can start with GO and use PRO on the difficult interactions, as long as you say what you covered.

6. **Draw an attack tree for one costly outcome** when several routes lead to it. The harmful result is at the top. OR means that one child is enough. AND means that every child is needed. Split only as far as the choice of a safeguard depends on it. If a child of an AND can be false while its parent still happens, repair the tree. Then mark which branches each proposal cuts, and which safeguards share one weakness.
7. **Write the findings:** condition, place, harm, first action and who takes it. Keep one finding when one decision settles it. Keep two when the harm, the evidence or the owner differ.
8. **Rank them** by the harm, and by how plausible they are with the controls that you have evidence for. "Unknown until the contract is checked" is a valid entry. A made-up number is not.
9. **Decide with the owner.** Show for each option what it protects, what it does to the people who use the system, and what would reverse the choice.
10. **Give each control an observation** that somebody else can repeat with made-up data: what is allowed, what is refused, what a repeat does and what happens in an outage.
11. **Write down what is open,** who can answer it, and what the design does if the answer is no.

Stop when every serious question in scope has a statement, a response or a reason to come back, and a name next to it.

## What to write in the design
- **In the HLD:** the scope, what is protected, the main flows with their boundaries, each protection decision with its reason and the options that lost, the risks that remain, and who accepted them.
- **In an SDD, or the HLD when there is none:** the detailed flow, the threat list, the tree and the privacy pass for that part, and a table that leads from each threat to its control and its observation.
- **In a design entry:** what must stay true, in words that somebody can check. When access goes on without a record, also who hears that records are missing. The line "Details" says where the threats and their controls are, because the developer builds from them.

| Nobody can check this | Somebody can check this |
| --- | --- |
| "Staff only" | "A support agent sees an address only while a ticket for that parcel is open and assigned to them" |
| "Encrypted" | "The courier gets the address, the weight and a reference for this delivery, and nothing else" |
| "Works when the log is down" | "Without a stored access record, no address is shown. Tracking without an address keeps working" |

- **For each open claim,** in the entry of the part that relies on it: what is assumed, who checks it and how, and what changes if it is false.
- **For each risk that remains (residual risk):** its scope, the reason, who accepted it and what opens it again.
- **For a change to a running system:** when the new rule takes effect, what happens to links, grants and records that already exist, and how to switch the new thing off.
- **Open it again when** a boundary, the purpose of data, an identity, a permission, a state change, a supplier or an assumption about failure changes.

## What to look for in a plan
- Every route to the protected change is on the list, with jobs, webhooks, imports, staff tools and scripts. A plan that only covers the web page isn't complete.
- The check runs on the server, in the part that decides, on that part's own current data. A hidden button is not a check.
- "The signature is valid" isn't used as "the change is allowed".
- Outgoing messages are built from named fields. The plan also says what goes into logs, metadata and error messages.
- Where the design depends on isolation, the plan says what each job's account may do, not its name, and tests what it can really do. A rule about imports in the code can't see a database grant.
- The plan says what happens with stale proof, with a repeat, with an access record that can't be written and with an outside service that is down.
- Refused cases have allowed cases next to them.
- What only a provider can confirm isn't planned as a fact. The part that decides can already be built with made-up data while that question is open. The channel stays off until it is answered.
- Two layers don't both rely on the same unchecked value.

## Watch for
- **The same finding under several names.** It looks like coverage.
- **A question reported as a proven weakness.** Not knowing how the matching works is an open claim. A known rule that picks the latest record is a weakness.
- **A diagram that follows the code folders,** or that only says App and Database. It hides a change of rights inside one box.
- **Only the happy path.** Failures, retries, deferred work and replies are where new data and new routes appear.
- **Numbers on a tree.** The tree doesn't say how likely a branch is, or that branches are independent. One shared account can open several of them.
- **An improvement on one branch that is sold as the solution.** Better proof of the provider doesn't touch the branch where staff go beyond their task.
- **A stand-in used as evidence about the provider.** It shows what we send. It can't show what they keep.
- **An outside event that decides.** "The courier says delivered" informs us. It doesn't prove that the receiver has the parcel.
- **A record that travels too far.** Security wants to know who did what. Privacy asks who else can use that record. Keep it, limit who reads it, and restrict exports.
- **A model that is frozen at its first approval,** and one that grows with every routine edit.
- **Your own list.** Threat lists drafted by language models have matched expert findings poorly. Treat yours as a draft: trace each item to a flow, and ask the people who know the work what is missing.

## Example
A parcel service wants a link in its delivery email that says "Change this delivery".

- **The crossing:** from an inbox to the service. The link proves that somebody has the email. It doesn't prove that the receiver decided.
- **Two threats:** "Somebody who can read the receiver's email opens the link and sends the parcel to their own address. The receiver loses it, and after the handover nobody can undo that." And: "A link from last week overwrites the address that the receiver changed yesterday."
- **The tree** shows that a better link isn't enough:

```text
A parcel goes to an address that nobody with authority chose [OR]
  A link is accepted without enough proof [AND]
    The link doesn't show who is using it
    Delivery treats the link as permission
  A staff change is accepted outside the agent's task [AND]
    The agent has no open ticket for this parcel
    Delivery treats being staff as enough
  The address changes without Delivery's decision [AND]
    Another process may write addresses
    The address counts as soon as it is written
```

- **The options for the owner:**

| Option | For it | Against it |
| --- | --- | --- |
| Sign in for every change | The strongest proof, and the fewest assumptions about inboxes | Shuts out people without an account |
| The link may only hold the parcel at the depot. A new address needs a sign-in | Most people finish quickly, and the costly change is protected | Two ways to build and to explain |
| Support looks at every request | Unclear cases get a person | A permanent queue, and nothing moves outside working hours. Support still needs its own access check |

- **The decision:** the owner takes the second option, and accepts that somebody with access to the inbox can delay a parcel.
- **The design entry for Delivery:** "Only Delivery changes where a parcel goes. A link allows one action on one parcel, for one version of its address, until the parcel is loaded. Opening it changes nothing. An older or expired link changes nothing, and leads to the sign-in. A new address needs the signed-in receiver. A support agent needs an open ticket for that parcel."
- **Still open:** whether the courier can stop a parcel that is already loaded. The owner's operations lead asks the courier. Until then the design promises changes only before loading.

## Done when
- Another reader can follow the real data through every crossing in scope.
- Every serious finding has a condition, a place and a harm, and a decision or an open question with a name.
- Every control can be observed, with an allowed and a refused case.
- The owner has accepted what remains, in words that they understand.
- The design entry says what must stay true, and what opens the question again.

## Then open
- `subjects/security.md`: for the baseline, and for everyday protection
- `cache/risk/formal_specification.md`: when the doubt is about the order of events
- `cache/describing/state_machines.md`: when it matters in which state an action is still allowed
- `cache/failure/integration.md`: when an outside service sends or receives messages
- `subjects/what_happens_when_it_fails.md`: when you decide what keeps working in an outage
- `cache/language_models/text_from_outside.md`: when a language model reads what strangers write
- `cache/practices/which_one_fits_secure_development_effort.md`: when the question is how much security work the whole process needs
