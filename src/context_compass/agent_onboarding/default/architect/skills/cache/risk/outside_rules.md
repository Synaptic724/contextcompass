# Rules from outside: design version

Purpose
- Turn what a law, a contract or a certifier asks for into promises that the software keeps, and that a stranger can check.

Use it when
- A law, a contract or a certifier asks for something, or the owner wants to know whether one does.
- An auditor or a customer wants to see where each rule is met.
- A rule changes on a certain day, or a new edition comes out.
- Somebody says "we need the certificate by summer".
- The software starts to keep health data or take payments, and nobody has asked whose rules come with that.

**Never tell a law or a standard from memory.** What you remember can be an old edition, and it sounds as sure as the right one. This skill doesn't say what any of them asks for, either. When the owner asks "what do we have to do?", answer:

"I can't tell you what the law asks for. I can list which data we keep, who sees it and where it goes. With that list, somebody qualified can say which texts count: a lawyer, and for data about people also your country's data protection authority. Until then, I protect it like any private data. Once we have a text, I turn each rule in it into a promise that we can check."

The **trail** leads from a rule to its proof: rule, part, check, and result with its version. Professionals call it traceability, and the table a traceability matrix.

## Don't use it when
- Nobody can name a text, and nobody outside will ask. Private data still needs protection (`subjects/security.md`), but no heavy process.
- It's one duty that one person can check. The plain way is enough: a line with its source in the design entry, one check, and that person's yes to the tested version.
- The rule is the owner's own, such as "returns are free for 30 days". That's `subjects/business_rules_and_words.md`.
- Something has already leaked. That's an incident, and stopping it comes first. Ask the owner at once what the law wants, because there can be deadlines.

## Ask first

| Ask the owner | What the answer gives you |
| --- | --- |
| Who says so? In which text and edition, and from which day? | The source. Without it, there's no rule yet, only a worry |
| Can I read the text itself? | The words to work from. A summary isn't the text. If you found the text yourself, the owner confirms that it's the right one |
| Who can say what it means for us, where the words leave it open? | The qualified person who confirms your reading. An AI agent can't stand in for that person |
| Which customers, data, places and services does it cover? | The scope. Only these need a trail |
| Who will ask for proof, when, and what will they accept? | How heavy it gets. If nobody will ask, it stays light |
| Who may allow an exception? | Often nobody here. The owner can promise more than the text asks for, and never less |

## What it costs
- Each change to a part under a rule touches its requirement, checks and proof. A trail that nobody keeps up still looks complete, and then it misleads.
- The qualified person takes time and money, and their next free day can decide the date. Tell the project manager early.
- **Heavy only where somebody outside will ask.** Take a line from this table only if somebody will ask its question:

| What an outsider asks | What answers it |
| --- | --- |
| Which rules was this version built and checked against? | The requirements have a version, and change only by a recorded decision |
| Did you test the thing that runs? | Each result names the version, the settings and the place |
| Could the builder have missed their own mistake? | Somebody who didn't build the part writes its checks |
| Did we see it ourselves? | Their own person watches the tests that they choose |
| Who decided, on which proof, with which limits? | A yes with a name, a day and its conditions |
| Can we look again next year? | The steps, the raw results and the decisions of each release are kept |
| What else did this change touch? | The trail, read backward before the change is agreed |

- Ask of each record which decision it supports. If there is none, drop it. Keep it if nobody could otherwise find out which version passed, or who decided.

## How it shapes the parts
- **First, look for a way not to have the data.** A payment page at the provider keeps card numbers out of all your parts. Whether the rule still counts then is for the qualified person to say.
- **One place enforces each rule, and every route goes through it.** If each reader has to remember the rule, one forgotten line breaks it.
- **The settings that a rule rests on are part of the promise.** Roles, limits and times for deleting change only with the owner's yes.
- **What has to be shown later is recorded from the first day.** Nobody can fill in an access log afterward.
- **You can say which version ran on a given day.** The service ticket says what is live, and since when.
- **If a supplier does part of it, write down what they promised, and what shows that they do it.** Their certificate covers their service, and not yours.

## Rules
1. **No text, no rule.** Name the text, the edition, the place in it and the day from which it counts. Until you can, write "open", and build no process for it. Nobody can show that they meet a rule without a name.
2. **Keep the text and your reading apart, and have the reading confirmed.** If it's wrong, every check below it can still pass.
3. **Fill in no number that the text doesn't have.** "Without delay" isn't a number. You may propose one. It counts once the owner has approved it.
4. **One requirement for each thing that can fail by itself.** "Only the depot sees it, and every look is recorded" is two. Otherwise, a pass on one hides a failure of the other.
5. **Write down a result that would prove it broken.** If you can't think of one, nobody can check it. Rewrite it.
6. **Write down what must never happen, beside what has to happen.** A refused request that's saved all the same breaks the rule, even when the message is right.
7. **A link isn't a result, and a result counts only for its version.** It names the version of everything that could change it, a supplier's part too. "Latest: passed" says nothing about what runs today.
8. **An exception isn't a pass.** It names who allowed it, how far it goes and when it ends.
9. **Start from the rules, never from the tests.** A list made from the tests hides every rule that nobody thought of testing.
10. **A certificate needs work that has already run under its rules.** An auditor looks at ordinary work and at exceptions, and both have to have happened.

## Steps
1. Get the text, and settle the scope with the owner.
2. Go through the text rule by rule. If you leave one out, say which one, why, and who agreed.
3. Write each rule as a requirement. That's a promise with a source, somebody who approves it, a result that would prove it broken, and what must never happen. Give each limit a unit, one case at the limit, and one just past it.
4. Where the words leave something open, the qualified person confirms your reading. Ask them one clear question at a time. Then read it back to the owner, who approves it. Ask what could still go wrong if the software kept every sentence.
5. Give each requirement the part that keeps it, and a check. Ask which result would convince somebody who doubts it:
   - Test: run it, then look at what was stored, sent and logged
   - Inspection: somebody reads the settings, the code or the text
   - Demonstration: somebody does the task while others watch. It can't show that nothing was saved
   - Analysis: a calculation, or a comparison of records
6. Choose how heavy it gets, with the table above.
7. The design engineer keeps the trail. Ask for it in two ways:
   - **Forward, for holes:** from each rule to a result on the version that goes live. It breaks off where a check was planned and never built, or passed only on an older version.
   - **Backward, when something fails or changes:** from the failed check or the changed rule to everything that relied on it.

**When a rule changes**
1. The project manager puts the day on the calendar. You say which promises it touches, and the owner decides about money.
2. Read the trail backward: which promises, parts, checks and earlier decisions rest on the old words?
3. Add what no trail shows: texts that customers read, contracts, and people who have to agree.
4. Make it a design change, with a decision that replaces the old one from that day. What happened before stays judged by the old rule. Ask what holds for cases that are open on that day.
5. Change its checks, and run them again. An old pass doesn't count for the new rule.

**When an auditor comes and there is no trail**, start from the rules. Find the part and the check for each one, and have it run on a clean copy of the version that's live. For the time before, show what the release tickets have. Call a hole a hole, with a name and a day for closing it. Never backdate.

## What to write in the design
- HLD: a table "Rules from outside", with a row for each requirement:
  - a short name in plain words
  - the text, its edition, the place in it, and the day from which it counts
  - the promise, and what must never happen
  - the part that keeps it
  - who confirmed the reading and who approved it, with the day. Or "open", with the question, who has it, and which use stays closed until then
- Decision record: the requirement that it serves, and what it assumes, such as the kinds of staff that there are today.
- Design entry: the promise, with the short name behind it. Then a developer sees that it isn't free to change.
- `tests_components_design.md`: the check, and the result that would prove the promise broken.
- In a public repository, never a gap that somebody could use. Tell the owner and the project manager directly.

## What to look for in a plan
- It names the requirements that it touches, and says whether a role, a limit, a field, a supplier or a text behind one changes. If so, the owner agrees before there is code.
- It lists the checks that run again, through every way in. They look at what's stored, sent and logged, and not only at the screen.
- It leaves an open number open, and loosens no check to get past it.
- Where an outsider will ask, somebody else writes the checks.

## Watch for
- "Compliant" or "by the standard", without the text, the edition and the version of the software. Using a standard's words isn't a claim to meet it. A claim takes proof for every rule in it.
- "Eight of eight rules have a test." One test can cover half of its rule. Count conditions, not links.
- Every part has passed, and nobody has tried the whole way through, or asked whether it helps people.

## Example

A parcel service takes a photo at each delivery. A large shop signs a contract, and section 7 says: "Photos are deleted after 30 days. Only staff handling a complaint may see them."

- **Too vague:** "Photos are handled as the contract says." No result could ever prove that wrong.
- **Asked first:** does that include the backups? The shop writes back that they may keep a photo 10 days longer.
- **Two requirements,** because each can fail by itself:

| Name | Promise, kept by Photos | What would prove it broken |
| --- | --- | --- |
| Photo gone | A photo may be there on day 30 after the delivery. On day 31 it's gone from the store and every report, and on day 41 from the backups | Somebody opens it on day 31, or a backup from day 41 has it |
| Photo for its complaint | Only staff with an open complaint about that parcel see its photo | A driver sees it, or somebody with a complaint about another parcel |

- **Then the shop wants 14 days from January.** Backward from "Photo gone" are the setting, its check, and an earlier decision: 30 days, because complaints come late. That reason still holds, so the owner has to choose. No trail shows the page that tells people "ask for your photo within 30 days". You add it by hand.

## Done when
- Every rule in the scope has a requirement, or a reason why not, with a name.
- Every reading is confirmed by somebody who may do that, or marked "open".
- Somebody who wasn't there gets from each rule to a result on the version that runs, and from a failed check back to its rule.
- Nothing heavy is there that nobody will ask for.

## Then open
- `cache/promises/which_one_fits_certification.md` when somebody asks for a certificate
- `cache/judging/outside_review.md` when somebody from outside looks at the design
- `cache/phased/which_one_fits_regulated_or_fixed_scope_delivery.md` when an outside approval shapes the work
- `subjects/security.md` to protect the data, and to decide who has to look
- `cache/data/deleting_personal_data.md` when a rule is about deleting
- `cache/data/invoices_as_pdf.md` when it's about what an invoice has to be
- `cache/risk/constraint_based.md` when the rules work against each other
- `subjects/record_a_decision.md` when a rule decides between options
- `subjects/keep_a_design_alive.md` to notice the next change in time
