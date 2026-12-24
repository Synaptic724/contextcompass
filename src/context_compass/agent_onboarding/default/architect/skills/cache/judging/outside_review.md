# Outside review: design version

Purpose
- Give people from outside what they need to judge the design, and turn what they find into decisions.

Use it when
- Somebody from outside wants to check the design: a customer's IT department before they sign, an auditor, or an expert whom the owner has asked.
- They've sent findings, and there are sixty of them.
- They've found nothing, and the owner asks whether that's good.
- A plan changes something that they have looked at.

## Don't use it when
- You're choosing how to judge the design yourselves. That's `cache/judging/which_one_fits_evaluating_an_architecture.md`, and `cache/judging/atam.md` if it's an ATAM.
- They ask where each rule of a law or a contract is met. That's `cache/risk/outside_rules.md`.
- They've sent a list of questions to fill in. The project manager runs that, and your part is in `cache/promises/a_customers_security_questions.md`.
- Only the team relies on the answer, and what you decide is easy to change. Your own review is enough.

## Ask first
Help the owner settle these with the reviewers, in writing, before anybody reads the design.

| Agree on | Because |
| --- | --- |
| **The question.** Which decision waits for this, and who makes it? For example, "Do we sign?" | Without it, nobody can say which findings matter |
| **The version.** The day and the commit of the documents, and what in them is built and what's only planned | Otherwise, they approve one thing and you build another |
| **Who looks.** What do they know, and did they help with the design? | Whoever helped asks what has been asked already. An agent that wrote part of it isn't an outside look either |
| **What they may see,** and who gets to read the findings | The owner decides, and sends the documents. You don't |
| **What's left out,** such as the inside of a supplier's system | You can't change it |
| **Who decides afterward.** They find. The owner decides what's done, and they decide whether that's enough for them | Their list is information, and not an order |

## What it costs
- Days of the owner, of the reviewers and of you, with weeks in between, because they'll ask for something that nobody has written down. Tell the project manager early.
- You get a picture of one version. A review finds things. It doesn't repair them, and it doesn't show that the software works.

## Rules
1. **Explain the decision, and don't defend it.** A finding is about a decision, and not about whoever made it. Whoever hears "mistake" starts to defend, and the review learns less.
2. **A finding has three parts:** the decision, what it does to which goal, and why. When one is missing, ask for it before you answer.
3. **"Nobody has decided that" is a finding,** and often the most useful kind. Don't make up an answer on the spot. Write it down as open, and get it decided.
4. **Their repair is a proposal.** There can be other ways to settle the same finding. Look at what each one does to the other goals.
5. **Nobody here can accept away what a law or a contract asks for.** Only whoever set the rule can allow an exception.
6. **"Nothing found" has to say what it rests on.** What did they look at, in which version, and what did they leave out? What became of the worries that you sent? What has to stay true for the design to hold? Without that, it's only reassurance.
7. **A result counts only for the version that they saw.** Nobody from outside has looked at what you changed afterward.
8. **A weakness that somebody could use never stands in a public repository,** neither on a ticket nor in the design. Tell the owner and the project manager directly.

## Steps

**Before: get the documents ready**

| Send | Before it goes out |
| --- | --- |
| One page in front: what the software is for, what the documents cover, and the version | What's only planned is marked as planned |
| The goals in the owner's words, with numbers, and what's fixed, such as a law or a budget | Each goal goes back to somebody who asked for it. Two that work against each other both stay in |
| The parts, what each one owns and promises, and the systems around them | Each part has one name everywhere, and each arrow says what it means |
| One to three of the most important things that people do, followed through the parts, and one to three changes that you expect | They'll ask what happens when a job stops halfway |
| The decisions, each with its reason and what it rests on | They look at the thinnest one first |
| What shows that it works: results, each with its version | "Impossible" without a result is only a claim. So is "meets the standard" |
| Your own worries: what nobody has tried, and what isn't decided | Then they can spend their days on what you didn't think of |

Two faults do the most harm, because people act on them: a planned part that looks built, and two sentences that contradict each other, so that a broken promise looks kept.

**While they look**
- When they ask for something that isn't there, write it into the design, and tell them what has changed since their version. What the code does today, look up, and say on which commit.
- "We haven't tried that" is a good answer.

**When the findings come**
1. Read all of them before you answer one. Put those together that say the same.
2. Ask back where one of the three parts is missing.
3. Group them by what causes them, and by the goal that they threaten. Give each group one sentence in the owner's words. An owner can decide about four groups, and not about sixty lines. When a finding threatens none of your goals, either a goal is missing, or it's a matter of taste. The owner knows which.
4. Propose an end for each finding:

| End | When | What you write down |
| --- | --- | --- |
| **Repaired** | The decision that waits can't be made without it | What will show that it's done. If the code doesn't do what the design says, it's a defect. If the gap is in the design, it's a design change |
| **Planned** | It can wait, or it belongs to a change that comes later | The day, or the change that it stands beside. There it gets decided before there's code |
| **Accepted by the owner** | They know it, would rather live with it, and no law or contract forbids that | Why, for how long, and what would open it again |
| **Answered** | The design holds | What it rests on, and the result that shows it |

5. Show the owner the groups, with what you recommend. The owner decides, and sends the answers.
6. If the reviewers set a condition, write down which result will show that it's met.

**When something changes later**
- Does the change touch a decision that a finding names, something that an answer rests on, or something that they never saw?
- Each result that it touches still holds, with the reason written down, or needs another look, or is unknown. Unknown doesn't count as holding. The owner decides whether the reviewers come back.

## What to write in the design
- HLD: who looked, at which version, for which question, and what they left out.
- Beside the decision: the finding, how it ended, and what would open it again.
- What an answer rests on, in words that a later change will run into, such as "only Stock writes the stock".

## What to look for in a plan
- It touches a decision that a finding names, or something that an answer rests on. Then that result is open again, before there's code.
- It builds what the reviewers proposed, and the owner decided something else.
- It's meant to meet a reviewer's condition, and it names no result that would show it.

## Watch for
- "Performance is a risk." No decision, no goal, no reason. Ask.
- Sixty new tickets the next morning.
- "They approved it", and nobody can say which version.
- An agent that worked on the design has read it again, and somebody calls that an outside review.
- A finding that names who forgot something. Write down the decision instead.

## Example

A bookshop wants to sell its shop software to a chain. The chain's IT department gets the documents of March 3, and sends 41 findings.

- "The search is a weak point." You ask which decision they mean. The search reads the same data as the orders, so orders wait when many people search. Now it has three parts.
- Nine findings have one cause. The owner gets one sentence: "When a nightly job stops, nobody hears of it, and we sell books that we don't have." Nobody had ever decided that. It gets **repaired**.
- A finding about a second warehouse is **planned**, with that change.
- "When the database is down, the shop is closed" is **accepted**. Two hours are bearable. It's open again when somebody promises more.
- "Two people buy the last copy at the same moment" is **answered**: Stock refuses the second one. That rests on Stock being the only part that writes the stock, and a test on this version shows it.
- In May, a plan lets the warehouse app write the stock itself. That answer is open again, and you say so before there's code.

## Done when
- Each finding has one of the four ends, and somebody who has it. "Noted" isn't an end.
- The reviewers have an answer to each one.
- Anybody can see which version they saw, and what has changed since.

## Then open
- `subjects/test_a_design.md` to look for the gaps yourself, before others do
- `subjects/goals_that_can_be_checked.md` when a goal has no number
- `cache/describing/architecture_description.md` when the documents aren't ready for strangers
- `cache/promises/which_one_fits_certification.md` when they ask for a certificate
- `subjects/record_a_decision.md` for what gets decided
- `subjects/keep_a_design_alive.md` to notice later changes
