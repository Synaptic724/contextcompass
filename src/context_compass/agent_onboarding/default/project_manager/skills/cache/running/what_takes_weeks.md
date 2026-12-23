# What takes weeks: planning version

Purpose
- On the first day of a plan, send off everything that only somebody outside can grant, so that the first go-live doesn't wait for it.

Use it when
- The plan has an app for a store, payments, mail or text messages, a program that people install, or a domain that somebody else looks after.
- "When is it in the app store?"
- "The payment company wants my company papers first."

Don't use it when
- You have it already, and it ends one day: `cache/running/what_runs_out.md`.

Ask first
- The owner: Is there a registered company, or is it you alone? That decides which account you can open. Turning a private one into the company's later means asking for it, or starting again.
- The owner: May strangers see your name, address and phone number? The stores show some of them, or all.
- The owner: In whose name is the domain, and who can sign in there?
- The architect: Which of these does the design need, and what would work without them?

What to apply for on the first day

As read on 23 December 2026. "Days" are working days where the provider says so.

| What | Who applies, with what | How long | What waits for it |
| --- | --- | --- | --- |
| A company number (D-U-N-S). It's free, and many companies have one | Owner, with the papers of the company | Often within 5 working days, at worst 30 days or more. Then 2 more until Apple sees it | A company's account at both stores |
| Account at Apple | Owner, or somebody who may sign for the company. A company needs the number, a working website, and a mail address at its own domain | Apple names no time | Trying it on other people's phones, and the store |
| Account at Google Play | Owner, with an ID. A company also needs its papers, the number and a website | A few days. For a private account, then a test with 12 people for 14 days without a break, and about 7 days for the answer | The store |
| The stores' look at each version | Developer, with a test login, a page on private data, and a way to get help | Apple: 9 of 10 within 2 days. Google: up to 7 days, sometimes longer. Microsoft: up to 3 working days | Every release |
| Taking payments | Owner, with ID, papers and bank account. The website has to show already what is sold, and for how much | Up to 10 working days. The first money can take 7 to 14 days from the first real payment | Real payments. Trying works before |
| Mail that doesn't land in the spam | Whoever can change the domain's entries (SPF, DKIM, DMARC) | Up to 2 days for each step. A new account for sending can be closed off until somebody has looked at it: up to 4 days, sometimes longer. A new sending address (IP) of your own, for thousands a day: two to six weeks of growing amounts | Codes, receipts, reminders |
| Text messages in the United States | Owner, with the company and the purpose | Often at once or within 5 working days, at worst 4 weeks | The same |
| Moving a domain, such as a .com | Whoever holds it, with a code from the old provider | Up to 5 days for the code, and 5 for the move. Often not at all in the 60 days after it was bought or moved, or its holder's name or mail address was changed | Often nothing. A site can change its place without it |
| Signing a program for Windows. For the Mac, it comes with Apple's account | Owner, with the papers of the company | A few working days. After that, Windows can still warn for weeks, until hundreds of people have installed it | People who load it from a website |

The rules that make it what it is
1. **The website comes first, also when the app is the goal.** The stores want to see it before they accept a company, and a payment company does too.
2. **Add up the chain.** Google Play with a private account: a few days, then 14, about 7, and up to 7. That's more than four weeks, and the 14 days begin only when there's an app to try.
3. **Plan with the longest time, and with one refusal.** Often it's something small: a crash, a text that still says "to do", or a trade name in place of the legal one.
4. **The owner opens the account, accepts its terms and hands in the papers.** You write every answer beforehand, so that they only copy it.
5. **Look for a way to open without it:** invited people through the stores' own test, the website in place of the app, or paying at the counter. Then it holds up one part, and not the opening.
6. **Look every number up on the day,** in the provider's own help pages, and write the day beside it. They change each year.

How to run it with this team
- **Plan.** Go through the table with the owner. Each row that counts goes on the plan ticket under "From the owner": sent on, answer by, the piece that waits, and the way round it.
- **Get ready.** One thing at a time, step by step (`working/put_a_decision_to_the_owner.md`).
- **Look.** Has an answer come? It goes to the owner's mail, perhaps to the spam, and a link in it can end after 7 days.
- **Replan.** Refused or late: say what was missing, send it again, and go on with the way round it.
- **Close.** What has to be renewed goes on the list of what runs out.

Watch for
- "We'll do that when the app is finished."
- Somebody who sells the company number. It costs nothing.
- Testers on paper. Google asks what they did, and what you changed because of it.

What a law asks for, such as a notice on the website, isn't covered here. Send that question to the owner (`cache/risk/outside_rules.md`).

Done when
- Every row that counts was sent off, and has a day, a piece and a way round it.

Then open
- `cache/running/open_for_the_first_time.md` for everything else that has to be there.
- `cache/promises/suppliers.md` before anybody signs with a provider.
- `subjects/forecasts_and_promises.md` when somebody wants a date.
