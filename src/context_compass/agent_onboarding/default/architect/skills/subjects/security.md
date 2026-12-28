# Security: design version

Purpose
- Find what's exposed and who could be harmed, and write each protection as a promise that can be checked.

Use it when
- Data or control passes to somebody else in a new way, such as a login or a payment provider.
- A new system has a login, money or private data. Then open this early.
- A change touches a role, an outside company, a private field, what data is used for, or what happens on a failure.
- An action would be hard to undo if the wrong person did it.

Don't use it when
- It's a local trial with made-up data, no live accounts and no outside service. Agree on the allowed data, and keep a few checks until real people or real data arrive.
- The roles, flows and protections are familiar, and the change adds none. The usual checks, a short review and a check of the permissions are enough.
- The code broke a rule that's already clear. Repair the code. The design only changes when the rule does.

Ask first
- Who could be harmed, even when nobody attacks and everything works as planned? A message on a shared phone can give somebody away.
- Which people and companies see private data or handle money?
- Which actions can't be undone? They need the strongest proof.
- What has to keep working when an outside service is down, or an access can't be recorded?
- What can an outside company prove? If it can't show something that matters, hold that use or choose a narrower design.
- What can be switched off if it goes wrong, and who already relies on it by then?
- Does a law, a contract or a customer ask for a certain review? Then a person has to look.

What it costs
- A threat model is a second description of the system, and needs upkeep. An old one still convinces people, and hides what changed.
- More proof is more work for the user, and some people can't manage it.
- Checks and access records add work to every protected request. Measure it under the expected load.

How it shapes the parts
- A trust boundary is a place where control, rights or the way a claim is checked changes. It can run through the middle of one program.
- The part that receives an outside message only passes on a request. It never decides.
- When the design relies on keeping two parts apart, give each its own account and database rights. A module name keeps nothing apart.
- Work that waits for an outside service runs apart from the main work, so an outage doesn't stop both.
- The access log is private too. Writing and reading it are separate rights.

Rules
- **One place enforces each rule, and every route goes through it.** That place is the part that owns the data, even when everything runs in one program. Who may call at all is checked at the door, once for all calls.
- **Check the action, the record and the reason, not only the role.** A driver is real staff, and has no reason to open a stranger's parcel.
- **Proof of who sent it isn't proof of who decided.** A verified message shows that the provider sent it. Who decided, about which record, and whether that's still current each need their own proof.
- **Refuse when the proof is missing, old or unclear, and give the person another way to finish.** Say which actions it covers and what goes on as usual.
- **When every access has to be recorded, no record means no access.** This also stops people who need the data, so the owner decides which work may go on.
- **A repeat changes nothing the second time.** Promise this wherever a click or a message can arrive twice.
- **Everything new starts with the least: no rights, no private fields, switched off.** Say who may open it up.
- **Send and log only what the purpose needs.** Count the metadata, and what the receiver keeps. Give each message its own reference, because a lasting customer number lets others connect them.
- **Give each running part only the rights that it needs.** It also covers jobs, deployment and restoring a backup.
- **A second layer counts only when it fails for a different reason.** Two checks that trust the same unproven claim fail together.

Steps
1. Pick the smallest scope that settles a question that matters. Name what you left out, what's worth protecting, and who could be harmed.
2. Draw a data-flow diagram: where data comes from, changes, goes and is kept. Include answers, logs, exports and backups. Mark the trust boundaries.
3. Walk through one normal use, one failure and one repeat. Give one person two open records. A sketch with a single record never shows the mix-up.
4. At each boundary, write what the sender claims, what the receiver checks, and what's only assumed. Each assumption gets an owner, and a plan for when it's wrong.
5. Ask the six STRIDE questions about the flows that matter, then about the stores and jobs around them.
6. Where the data is about people, ask what the sender gives away, what the transfer itself shows, what the receiver keeps, and whether the person knows and can stop it. LINDDUN has the full list.
7. When one costly outcome has several routes, draw an attack tree. Closing one route leaves the others open.
8. Rank by harm and by how plausible it is. Harm is worse when it hits many people or can't be undone. Write "unknown until the contract is checked", not a made-up number.
9. Answer each threat. First try to remove the data or the route. That's often cheapest. Then add protection. What's left goes to the owner, with its scope, its reason and what reopens it.
10. Decide who has to look before users get it. Usually whoever builds it is the second reader. It takes a qualified person who didn't design it when one of these is true:
    - A law, a contract or a policy asks for an independent review. An AI agent can't stand in for that person.
    - The change touches private data, an outside company's powers or a shared protection, and the harm would be serious or hard to undo.
    - You and whoever builds it can't check an assumption that matters.

    Give that person one clear question, the design, what the provider has shown, and any test results. Ask while it can still change the design. The answer covers only the version and settings they saw. If nobody can look, hold that part back.

What to write in the design
- HLD: the scope, the drawing, the threats with your answers, the accepted risks, the open assumptions, and what reopens the decision.
- SDD of the part that decides, or the HLD when it has none: who may do what to which record and why, what counts as proof, every refusal, which fields may leave, what gets recorded, and who can read each copy for how long.
- Design entry: the promises. Its line "Details" names the place of the rest.
- A threat names a condition, a place and a harm: "When <condition>, <who> can <do what> at <place>, so <these people> <suffer this>."
- A promise can be checked: "<Part> lets <who> do <what> to <which record> only while <conditions>. Otherwise <what happens>. Check: <what to try with made-up data, and what should happen>."
- Keep apart what's assumed, what's promised and what was seen to work.

What to look for in a plan
- It names the place that enforces each promise, and every route to it. A hidden button isn't a check.
- It says what happens to missing, old, unclear and repeated requests.
- It lists every new field that's sent, logged, exported or shown in an error.
- It says what each job's account may do, and which jobs share one.
- **Everything that's added from outside has a reason and a version.**
- Its tests have allowed and refused cases, through every route.
- It says what a stand-in for a provider can't prove, and who finds that out.
- It adds no reader, field, provider or use of the data that the design doesn't have. That's a design question first.

Watch for
- Threats that would fit any system. They name no place and no harm.
- STRIDE labels used to count or to rank. One threat under three labels is still one, unless the harm, the proof or the owner differs.
- "Staff only", "encrypted" and "works without the log". Write which staff for which record, who can read the content, and which work goes on.
- A drawing with only "App" and "Database", or one box for each code folder. Both hide where rights change.
- A contract taken as protection. The company does the work, and the owner still answers for the harm.

Example

A parcel service wants a link in a text message that lets people redirect a parcel.
- Too general: "Spoofing. An attacker could use the link."
- Threat: when the text is forwarded, or opened after the delivery was planned again, whoever has the link can make Dispatch send the parcel to a stranger. Nobody can get it back.
- Promise: Dispatch changes an address only for the signed-in recipient or the dispatcher of that parcel, and only while the request names the current delivery plan. Opening the link changes nothing. Anybody who's refused can call the depot. Check: with made-up parcels, send a current request twice, an old one and a stranger's. The address changes once.
- Assumption: the text company deletes its messages after a month. Whoever builds it checks the contract. Until then, the text doesn't name the contents.
- Left over: somebody else can use the recipient's unlocked phone. The owner accepts that as long as the parcels are cheap.

Done when
- Every threat that matters has a place, a harm, an answer and an owner.
- Every promise names the part that enforces it, and a check that somebody else can repeat.
- The owner has accepted what's left, and knows what reopens it.

Then open
- `cache/risk/threat_modelling.md` when the owner names the method, or a flow needs a full pass
- `cache/risk/outside_rules.md` when a law, a contract or a certifier asks for something
- `cache/promises/a_customers_security_questions.md` when a customer asks how their data is protected
- `cache/practices/which_one_fits_secure_development_effort.md` when it's unclear how much proof is enough
- `subjects/rules_that_must_never_break.md` when several people can act at once
- `subjects/what_happens_when_it_fails.md` when an outside service can be down or late
- `cache/access/which_one_fits_signing_in.md` when people have to log in
- `cache/access/roles_and_rights.md` for roles
- `subjects/record_a_decision.md` when the owner chose or accepted a risk
- `subjects/data.md` for how long each thing is kept, and what has to be deleted
- `cache/language_models/text_from_outside.md` when a language model reads what strangers write
