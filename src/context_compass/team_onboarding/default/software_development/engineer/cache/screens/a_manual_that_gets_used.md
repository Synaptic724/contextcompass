# A manual that gets used: coding version

Purpose
- Write the page that somebody opens in the middle of their work, so that they get one thing done with it.

Use it when
- "The people in the shop need a manual. Can you write it?"
- Somebody wants a help page in the program, or a sheet next to the till.
- There is a help page, and nobody opens it.
- Your change makes a printed page wrong.

Don't use it when
- The screen can say it: a clearer label, a sentence at the field, a message that says what to do. A page that says what a button does helps nobody.
- It's for people who build the software. That's `agent_onboarding/default/design_engineer/skills/working/write_a_way_in.md` of the design engineer.
- It's the owner's own page for the day when it breaks. The project manager writes that one.
- What a law asks for in instructions isn't covered here. Ask the owner.

Which pages
- **Most people don't read a manual.** They look for help when something stops them, and asking a colleague is often easier. So each page is about one task and stands alone. No tour of the screens, no introduction, no list of "frequent questions".
- **Find the tasks:** the agreed cases, what people have asked, and one working day as somebody from the shop tells it, with the rare tasks too. The project manager gets you the last two.
- **Write a page only for these:**

| Task | Where it lies |
| --- | --- |
| It starts or ends away from the screen, such as the evening count of the till | On paper where the hands are, and in the program |
| It's rare, or hurts when it goes wrong, such as a refund | In the program, opened from that screen. On paper when a customer stands there waiting |
| Nothing works any more | On paper only: whom to call, what still works, how to write a sale down, and who enters it later, once |

What one page looks like

> # Give money back when the card does not work
> The customer paid by card. Now the card is lost, expired or new.
>
> You need: the receipt and the goods. You do not need the card.
>
> 1. On the till, open **Sales**. Enter the number from the receipt. You see what the customer bought.
> 2. Select what comes back, and then select **Refund**.
> 3. Select **Same card as before**. This is right for an old card, too.
> 4. Compare the amount with what the receipt says for these goods. After the next step, you cannot change it.
> 5. Select **Give back**. You see **Refund sent**, and a slip comes out.
> 6. Give the slip to the customer. Say: "The money goes to the card you paid with. If you have a new card, your bank normally passes it on. If nothing comes in two weeks, bring this slip."
>
> | If you see | Do this |
> | --- | --- |
> | **Refund refused** | Do not give cash. Write the receipt number on the list "Open refunds". Call the shop lead |
> | **No answer** | Do not try again. The money may be on its way. Call the shop lead |
> | The customer is back, and no money came | Do not send it again. Do not give cash. Call the shop lead |
> | **Sale not found** | Check the number with the customer. Still not there? Call the shop lead |
>
> Shop lead: ____________ (write the number here by hand)
>
> Till version 3.2, 23 December 2026

- Two things in it aren't in the code. When cash is allowed is the owner's rule. Where a refund can go is the payment provider's rule, so look it up there. As of December 2026, that's normally only the card that was used. Some cards have to be there for it, such as Interac debit cards in Canada. Seldom, the money comes back to the shop, up to 30 days later. Then the shop still owes it, and the owner says who watches for that.

Rules for a page
1. **The title is the task, in their words, with the verb first.** Not "Refund module", and not a question.
2. **What they need stands before step 1.** Otherwise they stop halfway, with a customer waiting.
3. **One action in each step, and the place comes first:** "On the till, open". Two small ones in the same place may share a step. Leave explanations out, but no step, however obvious.
4. **What they see afterward stands in the same step.** It shows that they're still on the way.
5. **A warning stands right before its step.** People skip boxes that stand apart.
6. **Show one way only,** the shortest that also works with the keyboard.
7. **Use the exact words of the screen, in bold.** Write "select", because some click and others tap. "The green button on the right" is no use to somebody who can't see it. Name it, and add the place if it helps.
8. **The table has the messages that this task can really give.** Take them from the code. Without it, people guess at the worst moment.
9. **The file names the role to call, and never a person or a number.** On paper, somebody adds the number by hand.
10. **Sentences have 20 words at most, and one thought.** No figures of speech, and one name for each thing. Write "do not" and "cannot", because many people misread "don't" and "can't".
11. **Print it in 12 point or more, and in 14 for people who see badly.** Large print starts at 16. Set it anew, and don't enlarge it on a copier.

Pictures
- Take one only when words don't lead there: something small, hidden in a menu, or one of several that look alike. Or for a thing in the hand, such as where the number stands on the receipt. The step has to work without it. Some people follow a short film more easily.
- Each change of the screen can make the picture wrong, once more in each language. So cut it down to the part that matters.
- A browser test can take it, such as one with Playwright or Selenium, with made-up data. Then a new one costs a run, and somebody looks at it.
- No real customer, name or password, in a picture or in the text. Blurring can be undone. Use made-up data, or cover it with a solid color.

Where it lies
- **In the program:** the link stands in the same place on every screen, and opens the page for this task, not a table of contents.
- **A code for the phone** needs a phone, a network and your server, so never use it for the day when nothing works. Let it lead to an address of your own that stays when the page moves. Print it as large as you can, with an empty margin of four of its small squares. Scan the printed sheet.

How it stays true
- Each page carries the version and the day. It changes in the same commit as the screen.
- Let a test collect the words in bold from each page, and look for them in the program's texts. It fails when somebody renames a button. So nothing else is in bold.
- An old sheet on the wall is worse than none. Tell the project manager which sheets your change makes wrong. Somebody in the shop swaps them on the day it opens, and throws the old ones away. If the release is taken back, the old page comes back too.

Steps
1. **Plan.** Put the list of tasks on the ticket, and beside each one the rules of the shop that it needs, such as when cash is allowed. What the design doesn't say, the architect asks the owner.
2. **Build.** Do the task yourself in the test place, with only your page. Then the project manager gets the owner's yes to the words.
3. **Let somebody try it** (`working/let_somebody_try_it.md`). The project manager finds the person and the day: somebody from the shop who has never done this task.

How to find out that it works
- Give them the task, and not the page: "A customer wants the money back, and the card is gone." First see whether they find the page, then whether they do the right thing.
- Nobody explains or helps. Don't ask "Is it clear?", because people can say yes and still do the wrong thing. Ask "What do you do now?"
- Let one try end in **Refund refused**.
- Three to five people in a round is usual, and two rounds. When a small shop has fewer: one, correct the page, then somebody who hasn't seen it. Where a mistake harms somebody's health, that's far too few.
- **It works** when they found it, did it alone, and the right thing was saved.
- They did it without the page? Then drop the page.

When to push back
- The page has to explain a button or excuse a fault. Propose the better label. If the design fixes that word, ask the architect on the ticket.
- "Write down everything." Show which tasks people really asked about.

Done when
- Somebody new has done each task with nothing but the page, also when it went wrong.
- The owner has agreed to the words, and each sheet has somebody who swaps it.

Then open
- `cache/screens/several_languages.md` when people read another language. The words in bold are then those of that screen.
- `cache/screens/usable_by_everybody.md` for a help page on the screen.
- `cache/practices/release.md` when it goes out.
