# Suppliers: design version

Purpose
- Find out what another company really promises, and design for what it doesn't.

Use it when
- A promise of yours rests on another company, such as the one that hosts the software, takes the payments or sends the messages.
- The owner is about to accept a company's terms. The standard terms of a web service count too.
- A company announces a change, or your own promise changes.
- A company kept its terms, and your users still got nothing.

## Don't use it when

- Nobody has decided yet whether to buy it at all. Open `cache/existing/which_one_fits_make_buy_or_reuse.md` first.
- No promise rests on it, and another one is easy to get. Then a line with its name and its support address is enough.
- It's failing right now. `team/incident_loop.md` comes first.

## Ask first

- "What happens to your customers when this company stops for a day?"
- "Could we move to another one within a month, and what would it cost?"
- "What does it have to be able to do, whatever the price?" Settle this before you look at anybody. Otherwise the list bends toward a favorite, and a good total hides that one of these is missing.
- "Which decisions stay with us?" The payment company reports what happened to a payment. Who gets money back is the owner's rule.
- "Who may accept a gap?" It takes somebody with the right to it, such as the customer whose promise shrinks. You can't do it for them.

## Six questions for their terms

Ask them before anybody accepts the terms, and again whenever your own promise changes.

| Question | What to look for |
| --- | --- |
| 1. What exactly is measured? | That their interface answers, that the thing arrives, how fast they reply, or how fast they repair. These are four different promises |
| 2. Over which period, and how finely? | A month can hide a bad morning |
| 3. In which hours? | In whose time zone? Is Saturday a working day? |
| 4. What is left out? | Planned work, mistakes of yours, events outside their control, and plans that aren't covered |
| 5. What can you see? | Records with which you can check their figure, or only their own report |
| 6. What does a miss earn, and how is it claimed? | Most credits have a deadline and a limit. No credit brings an order back |

## How it shapes the parts

- **Compare the hours.** You promise 10 am to 10 pm every day, and their support is there from 9 am to 5 pm on weekdays. On a Friday, five of your hours have nobody there. On a Saturday, it's all twelve. Only you can fill those.
- **Translate their number.** They promise that their interface accepts messages. You promise that the customer gets one. In a month with hundreds of lost messages, they can keep their promise in full.
- **Keep the company behind one part.** Then a change of supplier touches one place.
- **Build your own check close to the customer.** It compares what was due with what arrived. Their status page says nothing about that.
- **Give them as little as possible.** An amount and an order number are enough to take a payment. An empty text field invites somebody to write private details into it.
- **Give the company whose outage hurts most a second way.** It costs money, and it has to be tried.
- **Look at your own tools too.** The alarm, the chat or the login that you need on a bad night may rest on the same company.

## Rules

The project manager works by rules 1 to 3 in the same words.

1. **A supplier can keep every promise and still fail you.** A complaint doesn't help then. Better terms or a second way do.
2. **Accepting standard terms is a contract too.** Nobody negotiated it, and it still settles what they owe you.
3. **Plan the leaving when you sign,** and not when you're angry.
4. **Each gap gets one of three honest answers.** A way around it, in the design. Better terms, such as support on Saturdays. Or somebody who has the right to it accepts the gap in writing, with a day for looking again. Silence is none of them.
5. **A company that a promise can't do without needs a number at least as high as that promise,** for the same thing. If it doesn't give one, the design has to work around it.

## Steps

1. Take each promise, and list the companies behind it.
2. Read their terms with the six questions.
3. Put their measure and their hours beside yours, and name each gap.
4. Choose one of the three answers for each gap, together with the owner.
5. Before the owner signs, look for these in the terms:
   - which data they hold, where and for how long, and how it comes back or gets deleted at the end
   - notice before their interface changes, or one of their own suppliers
   - a way to report something urgent, with the hours in which somebody is there
   - the records that your own check needs
   - how long they go on after notice, and what help you get to move
6. Plan the leaving: how long the old one goes on, what happens to the data, how the new one gets tried before customers depend on it, and who tells people.

What the law asks for isn't covered here, above all with data about people. The owner has to find that out before signing.

## What to write in the design

- In the HLD: which promise rests on which company, what that one promises, the gap, the answer, who accepted it, and until when.
- In a decision record: why this one was chosen, and against which conditions. At the next renewal, somebody can check whether the reasons still hold.
- In the design entry of the part that talks to it: what stays true while the company is down, what each of its answers means ("accepted" isn't "arrived"), and what it may get to see.
- The contract, its dates and its contacts aren't design. The project manager keeps them on the service ticket.

## What to look for in a plan

- The company's own words and numbers appear in one part only.
- "Accepted" and "arrived" are two different states, and "we don't know" is a third one.
- The way around can't send or charge a second time.
- The tests have a case in which the company is down, one in which the answer gets lost, and one in which it accepts and then does nothing.
- When its interface changes: old and new answers both get tested, and old records keep their old meaning.

## Watch for

- A contract that was signed for something else. Your use isn't on its list of urgent cases.
- "They have 99.9% too, so we're fine." Two numbers can count different things.
- A gap that was accepted once, and never looked at again.
- The cheaper offer that lacks one of the things you can't do without.

## Done when

- You can say for each promise which companies it rests on, and what happens when each one stops.
- Every gap has one of the three answers, and a name.
- The owner knows how to leave, and what that costs, before signing.

## Then open

- `cache/promises/service_levels.md` for the promise that rests on them.
- `subjects/what_happens_when_it_fails.md` for what users get while a company is down.
- `subjects/contracts_between_parts.md` for the part that talks to them.
- `cache/data/money_and_currencies.md` when they take payments for us.
- `subjects/security.md` for the data that they get to see, and `cache/language_models/a_language_model_inside.md` when they run a language model for you.
- `subjects/record_a_decision.md` for the choice.
