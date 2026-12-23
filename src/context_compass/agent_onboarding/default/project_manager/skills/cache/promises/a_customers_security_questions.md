# A customer's security questions: planning version

Purpose
- Give a customer answers that are true and can be shown, and notice when one of them stops being true.

Use it when
- A spreadsheet arrives: "Please answer these 200 questions by Friday."
- Somebody asks in a mail "Do you have SOC 2?", and waits for a reply.
- A new supplier, another place for the data or a new way in makes an answer wrong that a customer has from you.
- A year has gone by, and nobody has looked at the old answers again.

## Don't use it when

- The owner asks whether a certificate is worth it, or how to get one. That's `cache/promises/which_one_fits_certification.md`. The honest reply without a certificate stands there, too.
- They want to judge the design itself. The architect has `cache/judging/outside_review.md`.
- You ask a supplier. That's `cache/promises/suppliers.md`.

What follows from a wrong answer in law, and what a contract may ask for, isn't covered here. The owner has to ask somebody qualified.

## Ask first

- The customer: "What will you use, which of your data will we have, and when do you decide?" Many of the 200 may be about something else.
- The customer: "Is this a usual list, such as CAIQ or SIG? Would you take one that we've filled in already?"
- The customer, when they name a proof: "Which one exactly, for which part, over which time, and what would you take until then?"
- The owner: "Who answers in your name, and what may go to whom?" Until that's settled, you draft, and the owner sends.
- The owner: "Which AI services see our code, or a customer's data?" The one that this team runs on counts, too. More and more lists ask.

## The rules that make it what it is

The architect and the developer work by rules 1 to 3 in the same words.
1. **Every answer is a promise, and only the owner gives it.** It can end up in the contract.
2. **A yes needs a proof with a day on it.** The design, last year's list and "of course we do" are none.
3. **Answer what is true today.** What is planned, nearly done or half there is a no, and the text says how far it is.
4. **Never fill a gap with what sounds good.** An agent writes a perfect answer about a protection that isn't there, and nobody can see the difference. Write "we don't know yet, and we'll tell you by <day>".
5. **With "all", "always" and "every", look for the exception.** One old export or test copy makes the yes wrong.
6. **Say whose job it is:** ours, the customer's or a supplier's. A host's certificate covers the host, and we still answer for what the host does for us.
7. **Say no more than they ask.** No addresses, no names, no open weakness. From a penetration test, they get the testers' letter or a summary, and not the full report.
8. **Each answer has an end:** a day for looking again, and the event that makes it wrong.

## When they name a proof

| They say | It shows | It doesn't show |
| --- | --- | --- |
| SOC 2, type 1 | An independent accountant's opinion on one day: the controls are there, and well designed | That they work |
| SOC 2, type 2 | The same, and whether they worked over a period, mostly 3 to 12 months | That nothing went wrong. The exceptions stand in the report |
| ISO/IEC 27001 | A certifier's yes to the way in which a company handles its risks, in the scope that the company chose | That anybody has tried out this product |
| CAIQ, SIG, MVSP | What a company says about itself | That anybody has checked it |

- **Nobody is "SOC 2 certified".** It's a report with an opinion, on up to five subjects, such as security and availability. Ask which of them they need.
- **Neither SOC 2 nor ISO/IEC 27001 comes by Friday.** Type 2 takes the preparation, the whole period, and then weeks for the report: six to ten at two large providers. For ISO/IEC 27001, one certifier wants to see three months of ordinary work first.
- **What a small company can show without an auditor.** Today: proof from its own tickets, such as the day on which a backup was last put back. Then its own check against MVSP, a list of 25 controls that also suits companies that aren't ready for SOC 2. Then the short form of CAIQ (138 questions), or all of it (283). With the owner's yes, the whole one can stand in a public register. That's free, and counts for a year.
- **As of December 2026.** CAIQ is at version 4.1, SIG changes every year, and there's a draft of new SOC 2 criteria for examinations from the end of 2027 on. Look at the Cloud Security Alliance, Shared Assessments and the AICPA before you name one.

## How to run it with this team

**Plan**
1. Put the list in the private folder. A ticket says only that there are 200 questions, and by when. The customer's name, the answers and the gaps stay off it. If the answers have to go into a web page of the customer, the owner opens the account there.
2. Offer what's there: a standard list that's filled in, or the answers from last time. For a small order, that can be all they get. The owner says where that line is.
3. Go through all of it once, and sort before anybody answers:

| It's about | Who knows |
| --- | --- |
| What the software does now | The developer, with the proof |
| What it's meant to do, and where data goes | The architect |
| The host's rooms, hardware and people | The supplier's own report. Read what it covers, and until when |
| Our staff, offices, insurance, past break-ins, laws | Only the owner |
| Something that we don't offer | You. "Doesn't apply" always comes with the reason |

4. Give the developer all of theirs in one go, and not in forty messages.
5. If the day is too close, say so early, and ask which questions decide. A company with a team just for this takes ten working days for a list.

**Get ready: one file for all answers,** in the private folder. The next list starts from here.

| Question | Answer | Proof, with its day | Wrong as soon as |
| --- | --- | --- | --- |
| Are all backups encrypted? | Yes, since March 3. Files that your own staff export aren't covered | Setting on the live system, read November 12 | We change the host |
| Do you test your recovery every year? | No. We put one backup back on May 4, in two hours. We haven't tried losing the whole host. That's planned for February | Ticket of May 4 | The test in February |
| Do you have SOC 2? | No. Our host has a report for its own part. You can have our filled-in CAIQ today | - | We get one |

**Look** before it goes out:
- The same question often comes twice, in other words. Do the answers agree?
- Take five yeses, and have the proof shown. If one fails, check every yes.
- Is each text about this one question, and not about security in general? A customer may let a program score the answers. A good score says that they're clear and fit together, and not that they're true.

The owner gets one page: each no, each "doesn't apply", each new yes and each date, with what you recommend. They agree to this version, and send it.

**Afterward**
- The service ticket says which version of the answers went out, and when. The private folder says to whom.
- A date that you gave has a piece in the plan. Without the piece, there's no date.
- A no that several customers care about goes on the list for the next version.
- With each release and each new supplier, ask the architect and the developer: does it make an answer wrong?
- Once a year, somebody looks at each proof again. The day stands on the calendar of the service ticket.
- **When an answer turns out wrong, the owner tells everybody who has it, at once.** A supplier of the American government once heard that its security score was -142, and not the 104 that it had reported. It corrected that eleven months later. The case, with other failings in it, cost 4.6 million dollars.

## What changes for the other roles

| Role | What changes |
| --- | --- |
| **Owner** | Gives each answer, signs and sends the list, and decides what goes out only under an agreement to keep it private |
| **Architect** | Says what the design promises, and whose job each protection is |
| **Developer** | Finds the proof, and says no when there is none |

## Watch for

- "We're working on SOC 2." The customer hears a date.
- "Our host is certified", as the answer to a question about us.
- A letter for the time since the last report (a bridge letter). The company wrote it, and not the auditor.
- A supplier's certificate for the 2013 edition of ISO/IEC 27001. They all ended on October 31, 2025.
- 200 yeses within an hour.

## Done when

- Every yes has a proof with a day, and the owner has seen every no.
- You can say who has which version.
- Every date has its piece, and every answer has its end.

## Then open

- `cache/promises/which_one_fits_certification.md` when several customers want the same proof
- `cache/risk/outside_rules.md` when an answer becomes a rule in a contract
- `cache/incidents/security_incident.md` when it turns out that somebody has got in
- `cache/practices/secure_development.md` when a question turns up a weakness, or they want proof of how it's built
- `cache/risk/licenses_of_free_code.md` when they ask which free software is in the product
- `working/put_a_decision_to_the_owner.md` when a no needs money
