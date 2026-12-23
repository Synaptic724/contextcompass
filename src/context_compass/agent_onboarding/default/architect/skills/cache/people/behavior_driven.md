# Behavior-driven development (BDD): design version

Purpose
- Settle what the software should do by showing the owner pairs of cases that differ in one fact, until every result is agreed.

Use it when
- Two people who know the job can give different answers for the same action, and both sound right.
- A rule has a limit, a deadline, a repeat, or something that can change in the meantime.
- A wish hides its outcome behind a word such as "handles", "valid" or "rejects".
- A new rule meets an old one, and each is reasonable alone.
- The rule will change after the release, and somebody will have to know why it was so.
- The config locks it, or the owner asks for BDD, Gherkin, Specification by Example or acceptance tests before the code.

## Don't use it when

The plain way is a written rule that the owner has read and corrected, and a few checks that look at the right effect. Once a rule is settled, it catches the same mistakes. Stay with it when:

- The rule is settled, and its checks already run in the right place.
- The change is small and known, such as a label on a screen or a field that both sides agreed on. One checked example is enough.

Do something else when:

- The answer sits with somebody who can't be reached, such as a vendor. Well-written cases can't supply it. Keep the question open, and work on what is settled.
- The hard part is several writers at once, load, or failures between systems. A case says what should happen then. A mechanism and another kind of test make it so.
- Nobody knows what people value or understand. Watch them use it. Every agreed case can be green while nobody understands the message.

If the config locks BDD for a small piece, keep the method and write less: one pair in a small table, and a direct test. Four things have to stay. The owner sees the cases. Each case has an agreed result. A check can tell the results apart. A failed check leads back to the agreement. The notation, the number of talks and the tool are free. If the owner names a form of it, add what belongs to it:

- **Cucumber or Gherkin:** use the grammar and the version that the project has. Another notation needs their yes.
- **Specification by Example:** the scope comes from a goal, the agreed cases are run often, and they stay easy to find after the release.
- **ATDD:** the acceptance tests are agreed before the code. With the owner at the table and the cases in the owner's words, it is the same work.

## Ask first

Bring three views to every case (the Three Amigos): the policy, what the system can know and do, and what would prove the rule wrong. The first is the owner's, and the second is a developer's. One agent can bring more than one view. Also ask somebody who does the work every day. They know the case that everybody else forgets.

Start with the ordinary case. Then keep the action, and change one fact at a time. These changes bring up most of the open rules:

| Change this one fact | What it asks the owner |
| --- | --- |
| It was changed after the message, the label or the page was made | Does the request mean the old one or the current one? |
| It was changed, and later changed back | The value matches again. Is it still the one that the request was about? |
| The request doesn't say what it is about | Take the latest one, or ask? |
| Two people share a phone number, an address or an account | Whose is it, and may this sender act for the other one? |
| The sender's permission has ended | What may the answer still show? |
| The same message arrives twice | One effect, and the first answer again? |
| A new message comes after it is already done | What do they hear? "Done" would sound like a new effect |
| Exactly on the limit, and just past it | Does the limit itself still count? |
| Asked in time, finished too late | Which moment counts: sent, received, accepted or finished? |
| The normal moment has already passed when it starts | Do it at once, or skip it? |
| We do it, and not they | Is it the same rule? |
| It began under the old terms | Which terms apply? |
| It can't be done | What do they see, and what can they do next? |

For each case, also ask: what else should follow from this, and who else would notice?

How to ask:

- Show both cases of a pair side by side, in everyday words. Give each result that sounds right, and say what it leads to. Ask for one decision.
- Try every general answer on the next pair. An answer that fits the last two cases can be wrong for this one.
- Don't fill in the policy yourself, even if it seems obvious. If the owner can't decide yet, the case stays open with both results. Go on with the others.

## What it costs

| | The plain way | Agreed cases that are kept and repeated |
| --- | --- | --- |
| The owner's time | Reads one rule | Settles each pair before anything is built |
| Upkeep | Few moving parts. The rule and its tests can drift apart | The cases, their setup and the code that connects them have to stay in step |
| If somebody expected something else | It comes up late, and can cost a second design | It comes up early, if that pair was shown |
| What it tends to hide | Why a case matters. "Reject invalid requests" doesn't say whose data would leak | Which goals are missing, and what happens when two writers compete |

- Look at what changed lately. If it was the rules, kept cases pay off. If it was the screens, keep the checks on the screen few and thin.
- Cases that only programmers read are an expensive translation. The plain way does the same for less.
- When several teams depend on the same promise, a kept set of cases is worth more, and it takes more work to keep it the same for all of them.
- Cases and their logs can hold personal data. Use made-up people.

## How it shapes the parts

Every pair names a fact. That fact has to reach the place where the decision is made. So the pairs tell you what the parts have to carry, keep and hand over.

| The pair | The fact it needs | What the design has to do |
| --- | --- | --- |
| Before and after a change | Which version the request is about | The message, the label or the page carries the version. A date or a price isn't enough. It fails when something is changed and changed back |
| With a link and without one | What the request refers to | The part at the edge passes the link on, or says "unknown". It never fills in the latest one |
| Allowed and not allowed | Whether this sender may ask for it now | A second check with its own data. It is made again when somebody repeats a request |
| Repeated and new | The message's own identity | The identity is kept with the content and the first result |
| On the limit and past it | The moment that counts | That moment is stored as a fact. The time at which the work happens to run is another one |
| Done by them and done by us | Who did it | It is stored with the act |
| Old terms and new terms | The terms that they agreed to | The terms are stored with the thing |

- For each part, write what it needs to decide these cases, and what it owes to the next part.
- Use the pairs to weigh two designs. Give each one only the facts that it would really have. A design that can't tell apart two cases with different results is out. If several designs pass, the cases don't choose between them. Take the plain one.
- Every Then needs a place where somebody can read the effect. If there is none, the design adds one. Or a person checks it by hand, and the design says what that leaves open.
- If a deciding fact can change between the decision and the save, the design says how the two are held together, and what happens to the one that comes second. Write both orders down as cases.
- Recorded, handed over and arrived are three facts with three owners. A refund that is owed and a refund that has been paid are two.
- Cases say nothing about how many programs or databases there are. All of these parts can live in one.

## Rules

The developer has the same rules with the same numbers and the same words, and four more about the checks.

1. **A case counts once the owner has agreed to its result. Until then it is a question.** Somebody will build whatever a case says. In the design: each case is agreed, open or replaced. An open one has both results and the person who decides.
2. **Only the owner changes a case. A red check never does.** The case is the record of what was meant. In the design: who agreed to it, when, and which other result was turned down and why.
3. **The two cases of a pair differ in exactly one fact.** With two differences, nobody can say which one did it. In the design: that fact, in the owner's words. If it doesn't change the result, say so in the rule. Then the case can go, unless people could believe otherwise.
4. **Given is what was already true, When is one event, and Then is what somebody can observe.** "When the refund is granted" already contains the result. In the design: everything that led up to the event belongs to Given.
5. **Then names the effect, where the person who depends on it would look. A reply alone is not the effect.** People rely on the money, not on the message. In the design: what counts as done.
6. **A refusal is a result. It says what stayed the same and what the person can do next.** Somebody who hears nothing believes that it worked. In the design: the words of the refusal, and what it may not reveal.
7. **What a request is about and whether the sender may ask for it are two checks.** A matching label shows which order it is. It doesn't show who sent it. In the design: where each of the two comes from.
8. **The same message again gets the first result and adds no effect. A new message about something that is already done is a case of its own.** Senders repeat when an answer gets lost. In the design: how a repeat is recognized, by its identity and its content, and who may still see the first result.
9. **A fact that decides a case has to reach the decision. What the outside didn't say stays unknown.** A guess at the edge looks like a fact to everybody behind it. In the design: who supplies the fact, and what happens without it. "It isn't there" and "we can't reach it right now" are two answers.
10. **The general rule stays next to its cases. The cases explain it and don't replace it.** Code can pass five cases and break the rule on the sixth. In the design: one sentence above the cases that also covers those that nobody wrote down.

## Steps

Steps 1 to 6 are Discovery, and 7 to 10 are Formulation. Automation is the developer's part. A new question in any of them leads back to Discovery.

1. Start with the goal and the story: who wants what, why, and where this story ends.
2. Write the ordinary case. Then go through the table under "Ask first", one changed fact at a time.
3. Keep four lists: the story with its limits, the rules, the cases under each rule, and the open questions with the person who can answer them. This is Example Mapping. A tidy list can still leave out a condition that nobody has thought of.
4. Look for the case that breaks the rule. Ten ordinary cases also support a wrong rule.
5. Ask a developer about each deciding fact: can the live system know this, and from where? Do it before the owner agrees to the result. If it can't be known, the owner chooses again with that on the table.
6. Check the size. Many rules mean that the story is too big. Many open questions mean that it isn't ready for exact wording. Cut where the first part ends in something that people can see by itself. A recorded refund can be such an end. If the promise is that the money arrives, a cut there hides half of it.
7. Write the agreed cases so that somebody who wasn't there can follow them.
   - Take out each Given in turn. If the result still follows, leave that Given out.
   - Say what is still there, and not only what didn't happen. "The order is still open" also finds a change that went around the usual record. "No cancellation was recorded" doesn't.
   - Leave out clicks, field names and codes, unless they are the promise. An exact field belongs in a case about that interface.
8. Choose one form for each agreement, and keep only that one.
   - A table, when the event stays the same and one or two facts change.
   - A short story, in prose or in Gherkin, when the order of events matters, as in "swapped, then sent back".
   - One case with several records, when the case is about choosing between them. Two orders under one phone number, split into two cases, are easy in both.
   - Gherkin also has its keywords in other languages, if the owner reads one of them better.
9. Read the pairs back to the owner, and not only the finished file. In a finished file, nobody sees what was assumed.
10. Stop when another changed fact brings no new result and no new question. Of two cases with the same deciding facts and the same effect, one can go. The design keeps the few cases that explain the rule. The many that only test it belong in the checks.

When an agreement changes:

1. Decide whether it is a change. If the code breaks an agreed case, the code gets repaired and the case stays. If the result itself should be different, the owner decides. A green check can't accept that for them.
2. Put the new rule and the rules around it on one timeline. A reminder on day 30 and a deadline on day 30 are each reasonable. Together, the reminder comes too late.
3. Write pairs that tell the new agreement from the old one. Add a few controls: cases that have to come out as before.
4. Settle which moment counts, and whether the limit is included. Settle what happens when the normal moment has already passed.
5. Say which terms apply to what people already have, and store the terms with it. Say the same for work that is still waiting.
6. Keep what is owed apart from what has been paid or delivered.
7. List the neighboring cases that this doesn't decide. Nobody can read them out of the new ones.
8. Keep the old version with its cases. Write down what would reopen the decision.

## What to write in the design

- **HLD:** the words that several rules use, and what each status word means.
- **SDD, or the HLD when there is none:** each rule with its cases, in the form below. Group the rules by what people would look up, such as "sending things back". Don't group them by ticket or sprint.
- **Design entries:** the rule as a promise of that part, the names of its cases, and the facts that it needs, with where each one comes from. The line "Details" says where the cases are, because the developer builds from them. Name `behavior_driven` there. The project manager copies it to the design ticket, and that opens the versions of the other roles.
- **Design ticket:** the agreed cases with their results, the open cases with both results, and for each Then the place where the effect shows.

```
Rule: <one sentence that also covers cases that aren't listed>
Agreed by, on: <owner, date>    Applies to: <from when, for whom>
Cases:
- <name>: given <deciding facts>, when <one event>, then <effect, and where it shows>
- <name>: the same, but <the one changed fact>, then <effect>
Turned down: <the other result that sounded right>, because <reason>
Facts: <each deciding fact>, from <who supplies it>, without it <what happens>
"<status word>" means: <which record exists>
Open: <question>, <both results>, <who decides>
Decided elsewhere: <neighboring cases that this rule doesn't settle>
```

## What to look for in a plan

- It names every agreed case. For each one, it says where the check goes in and what it reads.
- The check goes in where the real channel goes in. It reads the effect where the person who depends on it would look.
- The setup makes the deciding fact as life does: one item that was swapped, and not two unrelated items. It doesn't already do what the case should show.
- It marks every fact that is made up in the test and that the live system may not have.
- It names a believable wrong version that each check would catch.
- Expected results come from the agreed cases, and not from the code.
- It covers the general rule, beyond the listed cases.
- Competing writers get a test of their own, on the real store.
- No case has changed. If one has to, the owner decides first.

## Watch for

| What you see | What to do |
| --- | --- |
| Every case is a success story | Keep the action, and change one fact |
| "When they cancel, then the system handles it" | "Cancel" assumes the success, and "handles" says nothing. Name the event, the effect and what stays |
| One word with two meanings: "confirmed" is "the provider took it" here, and "they're coming" there | Read both meanings aloud to the owner. Use two words |
| Somebody picked a result because it seemed obvious | Show the owner both results |
| The code already gives an answer, so the case looks settled | That is what it does, and not what was meant. Show it to the owner as one of the results |
| Cases that were written after the code, from the code | They have the form and not the agreement. Show the pairs |
| A rule breaks when a button moves | The case describes the screen. Move the rule out, and keep a screen case only for a real promise |
| Green cases as the reason to skip a lock, a contract or a trial with people | Each case speaks for its own conditions. Name the claim that is still open |
| A pile of cases, and nobody knows which goals are missing | Go to use cases for the goals and the endings |

## Example

A shop writes: "Customers can send things back within 30 days."

The ordinary case: a coat was delivered on March 1. The customer hands it to the carrier on March 10. The shop owes the price. Nobody disagrees. Now one fact changes at a time:

| Changed fact | Two results that both sound right | The owner decided | What it did to the design |
| --- | --- | --- | --- |
| Handed over on March 31, opened in the warehouse on April 3 | A refund, because they sent it in time. No refund, because it came after day 30 | A refund. The day of the handover counts, and day 30 is included | Returns needs the day of the handover. The day of arrival isn't enough |
| The box has the label of a smaller coat that was swapped since | A refund, because it is the same order. A question, because that coat is already settled | Ask the customer | The label carries the version of the item, and not only the order number |
| The box was sent by somebody who isn't the buyer | Money for the sender. Money for the buyer | For the card that paid | Two checks: which order it is, and who gets the money |
| The warehouse scans the same box twice | One refund. Two, because each scan starts one | One refund | A parcel keeps its first result |

Then a developer looked at what the carrier really sends, which should have come first (step 5). The day of the handover only comes for parcels with the shop's own label. So the question went back to the owner, with three ways: count the arrival and give more days, refund only with the shop's label, or let somebody check the receipt by hand. The owner took the second one. The rule became: "A thing that is sent back with the shop's label is refunded if the carrier got it within 30 days after delivery. Day 30 counts."

One pair of it, written down:

```gherkin
Feature: Send something back
  Rule: The day of the handover decides, and day 30 still counts

    Example: Handed over on day 30
      Given a coat was delivered on March 1
      And the carrier got it with the shop's label on March 31
      When the warehouse opens the box on April 3
      Then the shop owes the customer the price of the coat

    Example: Handed over on day 31
      Given a coat was delivered on March 1
      And the carrier got it with the shop's label on April 1
      When the warehouse opens the box on April 3
      Then no refund is owed, and the customer is asked where to send the coat
```

## Done when

- The owner has agreed to a result for every pair that this piece needs. Open ones are marked, with both results and who decides.
- Somebody who wasn't there can say why two similar cases end differently.
- A developer has confirmed where every deciding fact comes from.
- Each refusal says what stayed and what the person can do next.
- Each Then says where the effect shows.
- The results that were turned down are written down with their reasons.

## Then open

- `cache/people/which_one_fits_discovering_user_needs.md`: you aren't sure that cases are the right tool
- `cache/people/use_case_driven.md`: it isn't clear which goals and endings there are
- `cache/people/user_centered.md`: nobody knows what people understand
- `cache/domain/domain_driven.md`: the words themselves are in dispute
- `cache/contracts/contract_first.md`: a deciding fact crosses an interface that others build against
- `subjects/rules_that_must_never_break.md`: a deciding fact can change before the save
- `cache/risk/formal_specification.md`: it has to hold in every order of events, and not only in the named cases
- `subjects/changing_what_exists.md`: people already rely on the old agreement
