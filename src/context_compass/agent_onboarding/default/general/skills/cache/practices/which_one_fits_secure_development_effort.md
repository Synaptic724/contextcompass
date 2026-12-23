# Which one fits: How much secure-development process does a team need?

Purpose
- Choose how much security work and proof a change needs, and no more than that.

Use it when
- A change affects who can see or act on data, what a supplier can do, or what happens when a safeguard fails.
- A customer, a contract or a policy asks for SSDF, for traceability or for an independent review.
- Nobody can say which protections were checked on which build and settings.
- A security check runs on every change, finds nothing new, and someone wants to drop it.

The options
- **Targeted review inside the existing process.** The plain way. Keep using the requirements, build, review, release and response records that the team already has. Add one focused check on what this change alters.
- **Explicit SSDF mapping.** SSDF is NIST's Secure Software Development Framework, a list of secure-development practices and their tasks. For each task that applies, show who covers it, which existing record proves it, and what happens when a version, a supplier or an owner changes. The map points to records. It doesn't copy them.
- **Focused independent assurance.** A qualified person who had no part in the design answers one consequential question, with extra proof at the boundary in question. It's added to one of the other two.

The last two close different gaps. A map shows who covers what, and where the proof is. An independent review tests whether the claim is true. A project can need one, both or neither.

Every route protects the same people and meets the same release requirements. The project's own records have to answer four things, whichever route it takes:
- **Prepare:** which security requirements govern this change, what the supplier answers for, and who reviews, releases and responds.
- **Protect:** what was built, from what, and which version went to each target.
- **Produce:** which design and defaults give the protection, and how they were checked on this version with these settings.
- **Respond:** how a report comes in, how the affected versions and people are found, and what shows that the fix reached them.

Ask first

| Question | If the answer is | It points to |
| --- | --- | --- |
| What new data, authority or obligation does this change bring? | None. The same roles, data paths and settings govern it | Targeted review. Test the path that changed. Write down why the earlier results still apply to the rest |
| | A supplier gets sensitive data, makes a new decision, or changes access or how long data is kept | Model that boundary, check the supplier's role and limits, and get proof there. Add independent assurance when the consequence is serious or a rule asks for it |
| Does a binding rule ask for an independent reviewer? Is there a consequential assumption that the team can't check well enough itself? | Yes to either one | Independent assurance, before anyone can use the change. Whoever made the change can't give it. When it has to come from a person, an AI agent can't either |
| | No. A qualified peer can check it under the policy | Peer review inside normal delivery |
| Could a successor find the exact build, its dependencies and the settings in effect for every supported target, and the person who answers a report? | Yes | Keep the short route |
| | No. Versions, teams or suppliers change on their own, and the proof is hard to find | SSDF mapping |
| Did a customer or an agreement ask for SSDF by name? | Yes | SSDF mapping, in the edition that they name, with its own task numbers |
| What happened with the last real security notice or changed supplier setting? | The team found the affected releases and confirmed which targets got the correction | The present process works. Keep it |
| | The owners and versions were known, and the response was still late | Fix how notices reach the owner and the backup. A map wouldn't help |
| | It hung on one person, or it stopped when the fix was published | Fix ownership, the inventory and the check on each target. Add mapping or an independent exercise if the gap stays |
| What can the supplier show? | Its scope, the settings that it tested, support for this use, and a working way to report problems | Reuse its records |
| | Only that the package exists | Hold the risky use, or choose a narrower design that the supplier does support |
| What can be stopped safely if the change turns out wrong? | The feature can be paused, ordinary work goes on, and the settings in effect can be checked | A small opening with a clear stop condition can be enough |
| | People or other systems already depend on what it did | Plan how to help those already affected. Add assurance before it opens any wider |
| What would a broader review decide that today's proof can't? | A named question about the design, the supplier or the approval | Limit the extra work to that question. Name the decision, and what would settle it |
| | Nothing. It repeats current checks | Reuse the results that you have |

Where each one works best

| Option | Works best when | Doesn't when |
| --- | --- | --- |
| Targeted review | The flows are familiar, the permissions are known and the dependencies are supported. One team builds and runs the service. The release checks are current, and there is a credible way to stop and recover | The knowledge is in one head. That person assumes that a setting or a dependency didn't change, and nobody else can tell. Or a data flow, a setting or a supplier's condition is new, and no existing check looks at it |
| SSDF mapping | Producers, platform teams, suppliers and operators each cover a part. Several versions or settings stay in support for a long time. A customer wants to trace each task | The team's records already show who owns what. Then the map is a second description that drifts. Even a complete map doesn't show that the software behaves correctly |
| Independent assurance | A sensitive data flow, a supplier's authority or a service-wide safeguard changes, and a mistake would be serious or hard to undo. Or a binding rule asks for it | It's used on every routine change. Then one specialist becomes the queue. It's also worth little when the question is vague, the reviewer saw another build, or nobody looked at the live settings |

Team size doesn't decide this. It changes how many people can review, and how many handoffs there are. A small service with sensitive data can need strong proof. A large team can take the short route for a familiar change with working controls.

One change, three answers. A parcel service lets customers open lockers that another company runs:
- The agreement and the settings are reviewed, the records are current, and a peer can judge the risky parts. Use the targeted review.
- The app team, the locker company and a hosting team each hold a part of the history. Nobody can say who owns the settings in use. Use the mapping.
- The locker company will see home addresses for the first time, and nobody on the team can judge how it keeps them. Ask an independent reviewer that one question.

What each one costs

| | Targeted review | SSDF mapping | Independent assurance |
| --- | --- | --- | --- |
| Work | Little paperwork. It still needs protected release records, and time to review and respond even in a busy week | Setup, training and upkeep. Reuse the real records and automate the reliable checks | Specialist time, separate test access, and repairs |
| Time | A fix that is well understood moves fast. A supplier's change can still hold a release | Clear owners save time when a component changes. Waiting for sign-offs slows ordinary work | Early, it can prevent a redesign. Late, it can block the release |
| Records | Short and easy to keep current. Old reasons get lost when one person holds them | A successor finds the requirements, the proof and the owners. Copies drift | A report that is separate from the design is out of date as soon as the dependency changes |
| Tests | Quick to add a case. The person who built it and the peer can share the same wrong assumption | Shows what nobody tested. A link to a test helps only when its version, settings and result are known | Asks whether the test settings match the live ones. Repeating a good result teaches nothing |
| Growth | Works while the same small group knows which versions and settings are in use | Helps several teams and suppliers. One central decision on every change becomes the bottleneck | Doesn't stretch to every release. Keep it for shared controls and serious changes |
| Recovery | Enough for one service. A missing record stops the diagnosis when the usual person is away | Shows who acts, and where a fix applies. The response still has to be tried out | A rehearsal can show that stopping works. It can't call back what was already sent |

None of them slows the running software. The protections that they lead to can, such as an access check, an outside call or an audit entry. Test those under the load and the failures that you expect.

What combines, and what clashes
- **Mapping and independent assurance** combine when both gaps are real.
- **Threat modeling** combines with all three. It shows which boundaries need proof. A trust boundary is a crossing where identity, rights or assumptions change.
- **Risk-driven design** tells you when to stop. Name the failure that matters, pick the check that could answer it, and weigh what is left. Meet the binding requirements first. Nobody can accept one of those away as a risk.
- **Any development cycle** combines with all three. Review the design before the choices that are hard to reverse. Test the joined release. Then decide who can use it.
- **Automatic release** combines for changes that repeatable checks can judge. A required approval or a supplier decision still counts for the part that it covers.
- **OWASP ASVS** can supply the requirements to verify. Claim one of its levels only when every requirement that applies at that level and below is verified. The OWASP Top 10 is for awareness, and can't take that place.
- **Design review and code review** don't replace each other. SSDF keeps them apart, as PW.2 and PW.7.
- **One late gate for everything** clashes with all three. It repeats checks, and it finds design problems when they are expensive to fix.
- **Agents that draft faster than people can check** clash with all three. Start only as much as the reviewers can verify, and check the combined result.
- **A completion score** clashes with a claim about a release. "80% of the tasks are checked" doesn't show that this release keeps its promises.

What would change the answer
- **Back to the targeted review:** the same qualified people can show the requirements, the protected releases, the matching tests, the settings in effect and the response cover from a few records, even after a routine update or a handoff.
- **On to mapping:** new owners, parallel versions or supplier changes make the proof hard to find, or an agreement asks for it.
- **Add independent assurance:** an important boundary changes, a credible incident changes the risk, a reviewer can't answer the question that matters, or an outside rule asks for it. Start while the finding can still change the design or limit the first release.
- **Reopen an earlier decision:** the component, the settings, the roles, the target or the audience changes in a way that the proof relied on. Reopen only the claims that the change reaches. Carry an old result forward only with a written reason why the change can't reach it.
- **Drop a repeated check:** a current, qualified result answers the same question for the same scope, and whoever has the authority allows the reuse. Keep an independent check for as long as a rule requires it.
- **Hold:** the required reviewer isn't available, or a required safeguard is unproven. Hold the affected part. The rest can go on once it's shown to be separate.

Then open
- `cache/practices/secure_development.md` - for the targeted review and the SSDF mapping, and to get ready for an independent review (project manager and developer)
- `subjects/security.md` - to design or build the protections themselves (architect and developer)
- `cache/risk/threat_modelling.md` - when data or trust crosses a new boundary
- `cache/risk/risk_driven.md` - to decide when there is enough proof
- `cache/practices/which_one_fits_release_frequency_and_control.md` - when the build is already checked, and the only question left is who may release it
- `cache/phased/which_one_fits_regulated_or_fixed_scope_delivery.md` - when a contract or a rule fixes the scope or the approval
