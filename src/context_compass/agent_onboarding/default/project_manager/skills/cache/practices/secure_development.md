# Secure development (SSDF 1.1): planning version

Purpose
- Plan the security work into ordinary tickets, book the right reviewer early, and tie the proof to the exact release.

Use it when
- A piece handles sensitive data, changes who may do what, or brings in a supplier.
- The owner, a customer or a contract asks for SSDF, or for proof of secure development.
- A release candidate changes after it was checked.
- Someone reports a weakness in the software, or in something that it uses.

## Don't use it when

- **The same roles, data and settings still govern the change, and current checks cover it.** Use normal delivery. Write on the design ticket why the earlier results still apply.
- **The records already answer the questions, and nobody asks for SSDF.** They show who owns each protection, what was checked on which build and settings, and who answers a report. Plan a targeted review of what changes, and skip the map. A map would be a second description to keep up.
- **Someone only wants the label.** "We use SSDF" is no certificate, and no assessment of a product.

A small team is no reason to skip this. Size changes how many people can own and review the work. The risk of sensitive data or a changed supplier stays the same.

## Ask first

Ask the owner before the plan is agreed. Start with the reviewer. A qualified person can be hard to get, and a late finding is expensive to act on.

| Ask | What the answer changes |
| --- | --- |
| **Must a qualified person review this?** Does a contract, a regulator or your own policy say so? Does the design rest on something serious that the team can't check well enough itself? The architect can tell you that. Must that person be independent of the design? | **Yes:** book the person now, while a finding can still change the design. The affected part stays closed to users until the review is done. **No:** a qualified peer or an automatic check can do it |
| Does anyone ask for SSDF by name? | Ask which edition, which products and duties it covers, and which proof they want to see. Write that on the plan ticket. Version 1.1 has been final since February 2022. Version 1.2 came out as a draft in December 2025. Don't guess which one they mean |
| Which sensitive data or serious consequence crosses a new boundary? | The more serious or widespread it is, the stronger the design review, the supplier's conditions and the tests at that boundary |
| Who may release, who can stop it, and who receives reports about weaknesses? Who stands in for each of them? | This team has no role for these. Without a name, the release waits. When only one person covers the reports, agree how soon a report gets an answer |
| Which versions and settings have users now, and who can see them running? | Several versions or separate operators need records for each version, and a clear owner for the response |
| What can change without a new build, such as a supplier's component or a managed setting? | If it changes often, plan an automatic check of the settings in effect, and a short way to check again |
| What has to keep working when the new part is switched off? | It decides what can go on during a hold |

## The rules that make it what it is

SSDF is NIST's Secure Software Development Framework. It's a list of practices, not a development cycle. It goes inside the cycle that the project uses.

| Group | Its practices |
| --- | --- |
| **Prepare the Organization (PO)** | **PO.1** security requirements for the development work, the product and the suppliers. **PO.2** roles, training, and commitment from whoever is in charge. **PO.3** connected tools that leave proof behind. **PO.4** criteria for the checks, and safekeeping of their proof. **PO.5** separate and protected environments |
| **Protect the Software (PS)** | **PS.1** access to every form of code only for those who need it, including configuration and build instructions. **PS.2** a way to verify that a release is the real one. **PS.3** each release archived and protected, with the origin of its components |
| **Produce Well-Secured Software (PW)** | **PW.1** a design that answers the risks. **PW.2** design review. **PW.4** reuse of well-secured components, verified for as long as they're in use. **PW.5** secure coding. **PW.6** secure build settings. **PW.7** code review or analysis. **PW.8** tests on the running software. **PW.9** secure defaults |
| **Respond to Vulnerabilities (RV)** | **RV.1** find and confirm weaknesses, with a policy for taking in reports. **RV.2** assess, prioritize and fix them. **RV.3** find the root cause, and keep it from coming back |

Version 1.1 keeps some older task numbers only to show where a task moved. Don't plan work for those.

1. **The groups are lines of work, not phases.** Their order says nothing about schedule or priority. A supplier's notice in the middle of building means response work that same day.
2. **The task counts. The examples beside it are optional.** Decide how to do each task by its risk, what is feasible and what it costs.
3. **Say what has to be observed before the results come in.** A requirement names who, which data or action, and when the right ends. A criterion says what has to be seen, where, and on which change. "Secure pickup" is neither.
4. **Every protection has a requirement, a check, proof, and a person who decides what happens next.** Put all four on the ticket.
5. **Someone who had no part in the design reviews it.** That's a qualified person, or automation, or both. It happens before the team builds on a risky assumption. SSDF leaves it to the project to say what "qualified" means, so write that on the plan ticket. For automation, write on the design ticket which requirement it checks and what it covered. A code review is a separate check, and neither one replaces the other.
6. **A result belongs to the exact build and settings that were checked.** A version label isn't enough when it can be moved to another build.
7. **Carry an old result forward only with a written reason why the change can't reach it.** Without a reason, check again or leave it open.
8. **An unknown status stays open. Never write it down as passed.**
9. **Which file it is, what it does, who allowed it and what is running are four questions.** A valid signature answers only the first.
10. **Installing and opening are two decisions.** A build can run in production with the feature off. Each decision names the build, the settings, the target and who may use it.
11. **Only someone with the authority can accept a remaining risk.** Put the reason, the scope, the end date and what would reopen it on a decision ticket. Nobody can accept a binding requirement away.
12. **A map points to records. It never copies them.** Copies drift. A task that doesn't apply gets a reason. Without a compiler, the compiler step doesn't apply, but PW.6 still covers the interpreter and the build settings.

## How to run it with this team

### Agents instead of people

| The method expects | Here |
| --- | --- |
| People trained for their role | The developer's plan shows the understanding. It says what has to stay protected, and walks through the steps with made-up data |
| A restricted workspace for each contributor | Everyone works in one folder. So the ticket names the parts and the records that this piece may change, and only one open piece changes a given rule |
| A colleague who gives a second opinion | Another agent's reading can find a gap. It never replaces a required independent person |
| People who remember the history | The ticket remembers. It holds the last build and settings that were checked, what is on hold, and who decides next |

### Where it sits in a piece

1. **Before the piece is ready:** the design review, the supplier's proof, and the reviewer's time.
2. **In the developer's plan:** what has to stay protected, which outside component is new, and which earlier results the change reaches.
3. **In the design engineer's patch:** new outside components, and new routes to protected data.
4. **When the developer hands over:** the results, for the exact build and settings. A required reviewer answers for that same build.
5. **At the end:** the release decision and, separately, the opening. Both belong to the person that the owner named.

### Plan

1. **Spread the security work over the pieces that it belongs to.** Don't save it for one ticket at the end. One late gate repeats checks, and it finds design problems when they are expensive to fix.
2. **Order by what the work relies on.** The design review comes before the piece that builds on the risky assumption. The supplier's proof comes before the piece that depends on it.
3. **Count the review time.** Add up the shared design once, each build, and something extra for each changed outside component. Keep the same criteria for every build. When it doesn't fit, take fewer builds, open to fewer people, release later, or find an outside reviewer.
   Example: the reviewer has 100 minutes. The design takes 25, each build takes 20, and the changed component takes 20 more. Three builds need 105, so one moves. Two need 85, and that leaves time for a closer look. This counts review time only. It says nothing about how safe the software is.
4. **Limit what is in review.** With one reviewer, start with one security-sensitive piece at a time. It counts as in progress until it's verified, not until it's drafted. Meanwhile, agents can prepare work that doesn't touch the product, such as draft test cases or a component list.
5. **Give each opening a way to stop.** Plan a test of what has to keep working while the new part is off.
6. **Write a dependency as something to observe.** "The new label service runs at the pilot site" can be checked. "The label work is done" can't.
7. **Give agents only the access that their piece needs.** That leaves out production, publishing and real records. Keep changing, building, publishing and opening apart where the risk asks for it.
8. **Make the map only when someone asks for SSDF, or when nobody can find who covers what.** Write it on the plan ticket, with one line for each task that applies.

A few lines of a map, for a parcel service that lets customers open another company's lockers:

| Task | Who covers it | Record that proves it | Reopens when |
| --- | --- | --- | --- |
| PO.1.3 requirements for suppliers | The architect writes them. The owner agrees them with the locker company | The supplier's part of the design, and the company's answer | The company changes its terms or settings |
| PW.2.1 design review | The named reviewer, who had no part in the design | The review on the design ticket, with what was looked at | The boundary or the supplier changes |
| PW.6.2 build settings | The developer | The approved build settings. There is no compiler, so only the interpreter and the packaging count | The build tools change |
| RV.1.3 policy for reports | The person that the owner named, and a backup | The address for reports, and the steps to follow | One of the two changes |

Where the work goes in each cycle:

| Cycle | Security work |
| --- | --- |
| Scrum | Accepted security work goes in the Product Backlog. The checks go in the Definition of Done. Opening it in production is still a separate decision |
| Kanban | A piece counts against the limit until it's verified |
| Any short iterations | Review the design risk before the risky slice is built. Look at real behavior during the iteration. Check the exact release when it's put together |
| Fixed plan | The security requirements and the proof for acceptance are part of the commitment. Run the checks on each build. Revise both when the design or a supplier changes |
| Hybrid | Integrate all the time. Keep a separate approval for when an outside commitment or a shared opening changes |
| Stage gates | Keep the proof current during the work, so that the gate decides on today's facts |
| Continuous delivery or deployment | Test the combined change, and move the same build forward. Automatic release is for changes that repeatable checks can judge. A new use of sensitive data or a changed supplier can still need a person's decision |

When `required_before_code` is `none`, a binding review still comes before anyone can use the affected part. Tell the owner that the setting doesn't lift it.

### Get ready

A piece with a protection in it is ready when its design ticket has all of this:
- who may do what with which data, and when that right ends
- what has to be observed, where, and on which build and settings
- what the supplier has shown, and what is still an assumption, with an owner for each one
- the reviewer's name and time, when a person is required
- which earlier results still count, and why
- the parts and the records that this piece may change
- made-up data and a test account, so that nobody needs real records
- how to stop it, and what keeps working then

**From a supplier, get:** which versions and settings it supports, what it does with the data and how long it keeps it, how it announces changes, whom to tell about a weakness, and which proof it shares.

**When an independent person has to review,** give them one clear question and what they need to answer it: the design, what the supplier has shown, the results with their build and settings, and access to the test setup. Plan a new test where the old proof leaves the question open. The finding counts for that build, those settings and those users. An approval of the wrong build, or of settings that nobody looked at, is worth little.

Filled in for the lockers:

| On the ticket | Filled in |
| --- | --- |
| Requirement | Only the person that a parcel is for can open its locker, and only while the parcel waits there. A redirect ends that right, in the app and at the locker company |
| Goes outside | Parcel number, locker number and end time. No name and no address |
| Check | On the candidate build, with a test account at the locker company: the recipient gets in. Someone else, and the recipient after a redirect, are refused by both systems. Every attempt is in the access log |
| Already open | A door that is open during a redirect stays on the list until the company confirms that it's shut |
| Proof | The results, with the build and the settings that were checked. The company's own record for the same parcel number |
| Decides | The named reviewer says whether the design holds. The owner opens the lockers at one site |
| Stop | The person on duty switches the lockers off. Home delivery goes on |

### Look

Each time that you look at the open tickets, ask:
- **What waits for review, and for how long?** Agents can draft faster than a person can check. When the wait grows, start fewer pieces or cut them smaller. More drafts make it longer.
- **Is a required person still not booked?** Bring it to the owner today.
- **Which build and settings does each result name?** Without them, it doesn't count for the release.
- **Which claim about a supplier has no owner?** Make it an open question with a name on it.
- **Did a summary take the place of the proof?** An agent's summary shows where to look. The record behind it supports the decision.
- **Did a notice come in about something that the software uses?** Start the response now, whatever the plan says.

### Replan

**A candidate changes after it was checked**

1. Hold the opening of the affected part, and write the reason on its design ticket. Other work goes on once it's shown that the change can't reach it. While that isn't sure, keep people on a way that is known to work.
2. On the same ticket, write down exactly what changed.
3. Have the developer mark every earlier result, and have the reviewer agree with the reasons:
   - **still applies**, with the reason
   - **check again**
   - **open**, while nobody can tell what the change reaches
4. Make tickets for the last two only.
5. Keep the old decision and its proof with the old build. Put the new decision next to it.
6. When the new results come too late for the planned opening, move the opening. Don't open on the old proof.

| What changed | Usually still applies | Check again |
| --- | --- | --- |
| An outside component in the build | The requirements. Results on routes that don't use the component | Whether the design still fits it, the component list, and each joined test that runs through it |
| A supplier's setting, with the same build | The identity of the build, its component list and the code review | The setting in effect, and each joined test that depends on it |
| Only the reviewer or the policy | The build and its test results | The decision. A reviewer who has since worked on the design isn't independent anymore |

A valid signature on the new build shows which file it is. It doesn't bring the old results along.

**A report comes in**

1. Write down where it came from, which versions and conditions it names, and what isn't confirmed yet. That goes in the protected place, because few may read it. The ticket gets a pointer.
2. Have a developer sort every supported release, and every saved build that you might go back to: **affected**, **not affected** or **unknown**. Each needs its proof. Don't go back to an unknown one.
3. Weigh how serious it is, whom it can reach and what a delay costs. Then reduce the harm, for example by switching the feature off. This is a mitigation, so the weakness is still there. Switching off stops new use. Check what was already open.
4. Plan the fix as a new candidate, with its own checks, its own risk decision and its own opening. A severity score helps with the priority. It doesn't show which of your releases is affected.
5. Track these one by one: temporary protection, checked fix, published, installed on each target, people told, people who confirmed, working again. When customers install the software themselves, you know what was published, and only they know what is installed.
6. When they differ, put both times on the ticket: when it happened, and when it was recorded. A later observation doesn't fill an earlier gap.
7. Keep the question of earlier harm open, with its own owner, even after the fix is in.
8. Look for three causes: why the weakness was there, why it was found late, and what led to the harm. Look for the same mistake in other places. Then change the check or the practice, and see whether it works on the next pieces.

**Bring to the owner:** a required reviewer who isn't available, a supplier who can't show a setting, a remaining risk to accept or refuse, and what to tell the people affected. Come with the choices: fewer people, a later opening, a narrower use, or an outside reviewer.

### Close

1. Before the opening, whoever releases compares the build and the settings in production with the ones that were checked. A pass in the test environment doesn't cover the settings in production.
2. Record the release and the opening as two decisions.
3. Write on the design ticket what was seen after the opening, and for which period. That is a separate record from the decision.
4. Keep what a later report has to be matched against: the build, its component list with origins, the settings, the results and the decisions. Outside services aren't in the build, so list them and their settings separately.
5. Write the handoff on the design ticket: the last checked build, settings and target, what is on hold and why, what is still open, and who decides next. Whoever resumes looks at the real state first, before doing anything again.

| How the software ships | Keep |
| --- | --- |
| A package with long support that customers install | Exactly which release went out, its components, the expected settings, and where your responsibility ends |
| A hosted service that changes often | Which version, settings and switches applied to which users, and when. Today's state doesn't show last week's |
| A component or a setting that changes while the service runs | The old one and the new one, the moment of the switch, and what was still in progress |

## What changes for the other roles

| Role | What changes | Practices |
| --- | --- | --- |
| **Owner** | Names the people who review, release, stop and answer reports, each with a backup. Agrees the conditions with the supplier. Accepts or refuses a remaining risk, in writing. Decides what the people affected are told | PO.2 |
| **Architect** | Leads the security work in the design. Finds where data or trust crosses a line. Writes each protection as a promise with a check. Can't be the independent reviewer of a design that they made, so checking a developer's plan doesn't count as that review | PO.1, PW.1 |
| **Developer** | Enforces each protection in one place, on the server. Every default is the safe one. A new outside component needs a reason. Hands over the build, the settings, the results and what is still open | PW.4 to PW.9, PS.2, PS.3 |
| **Design engineer** | Lists the outside components, both the ones in the build and the services that run elsewhere. Reports a second way to protected data | PS.3.2 |
| **The named reviewer** | Reviews the design before the team builds on it. Answers the question on the ticket, for the build and the settings that it names | PW.2 |
| **You** | Put the checks on the ticket before the work starts. Keep the map, if there is one. Keep a response moving until every part of it is settled | PO.4, RV |

PO.3, PO.5 and PS.1 are about the tools, the environments and the access rights. No role here owns them. Ask the owner who looks after the build tools, the test accounts and the machine that the agents run on. Look at the access rights again whenever someone joins or leaves.

One person can hold several of these jobs where the policy allows it. When that person made the design, the independent review is still missing.

## Watch for

| What you see | What to do |
| --- | --- |
| "SSDF compliant", without a scope | Ask which edition, which product and which proof |
| "90% of the tasks are done" | Ask what that shows about this release. A score doesn't show that the release keeps its promises |
| A green run and a signed release with the same version label | Compare the real build in each record, and what runs on the target |
| "The fix is on all targets" | Read the installation record of each target, and look for gaps in time |
| A check that is always skipped, or met with last week's result | Find out which protection it covers. Repair the owner, the proof or the scope |
| Agents that agree with each other | Ask what each one read. The same incomplete supplier record leaves the same gap in all of them |
| Personal data or full access logs in a ticket | Move them to the protected place. Keep the result and a pointer |
| Every change waits for one sign-off | Keep the sign-off for a new use of sensitive data, a changed supplier and a required review. Let repeatable checks handle the rest |
| "More agents will make this faster" | Don't promise it. Measure similar work first: how long reviews wait, how much comes back, and what is found after release |
| "The new check works, we find fewer problems" | Compare similar releases. Count problems caught before the opening, problems found after it, and holds that weren't needed |

## Done when

- The owner has said whether a qualified person must review. That person is booked, or isn't needed.
- Releasing, stopping and answering reports have a name and a backup.
- Every protection has a requirement, a check, proof, and a person who decides.
- Every result names its build and settings. Every older result in use has its reason.
- Everything that is unknown is marked open and has an owner. Nothing required is still open in a part that people can use.
- If there is a map, each task that applies points to a record, and each other task has a reason.
- The way to stop has been tried out, and what has to keep working did.

## Then open

- `cache/practices/which_one_fits_secure_development_effort.md` - first, when it isn't clear how much of this the project needs
- `subjects/cut_and_order_the_work.md` - to cut the pieces around the design review and the supplier's proof
- `subjects/keep_work_flowing.md` - when review is where the work gets stuck
- `cache/risk/threat_modelling.md` - when the design uses it to look at a boundary
- `cache/practices/ci_cd.md` - to run the checks on each build and move the same build forward
- `cache/practices/which_one_fits_release_frequency_and_control.md` - when the open question is who may release, and how often
- `cache/phased/which_one_fits_regulated_or_fixed_scope_delivery.md` - when a contract or an approval fixes the plan
