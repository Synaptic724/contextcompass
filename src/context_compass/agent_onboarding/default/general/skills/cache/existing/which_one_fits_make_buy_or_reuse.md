# Which one fits: make it, buy it, or reuse something?

Purpose
- Settle whether the team makes something, buys it or reuses it, by the few rules that it has to keep and by everything that it costs.

Use it when
- Somebody asks: "There's a service that does this for 40 a month. Why are we building it?"
- Step 5 of the design conversation needs a finished product among the options.
- A salesperson or a product page says that it does everything.
- Somebody is about to write what every business needs, such as payments or messages. For signing in, begin with `cache/access/which_one_fits_signing_in.md`.
- A contract is about to renew, the price goes up, or a supplier gives something up.

The options
- **Do without, for now.** The plain way. Somebody does it by hand.
- **Reuse something.** A package that runs inside one of your own parts, or a good part of what the owner has already.
- **Subscribe to a service for one job,** such as taking payments. It does the work, and your software keeps the decisions.
- **Take a finished product for the whole job.** Its way of working becomes yours.
- **Make it.** The team designs it, builds it and looks after it.

Ask about the whole system first, and then about each part. The result is often a mix.

Ask first

| Ask | If the answer is | It points to |
| --- | --- | --- |
| 1. What does it have to keep, whatever else it can do? | A few rules that nothing else can make up for (musts). Most of them stand in the HLD already: what must never happen, the goals, and what is fixed | Agree on them with the owner before anybody looks at a product. Afterward, they get bent to fit the favorite |
| 2. Does every business need this, or is it what this software is for? | Every business needs it, and it's done much the same everywhere | Take what exists |
| | It's what the software is for | Make it, unless a product keeps every must |
| | It belongs to this business, but its rules are few | Make it in the simplest way |
| 3. How much of it do you need now? | A few cases a month | Do it by hand. A connection would cost more than it saves |
| | One table and one screen | Make just that. A product can still come later |
| 4. Which decisions have to stay with you? | Some, such as who gets money back | A service for one job. It reports what happened, and you decide what that means. Somebody on your side has to be able to check the report |
| | None. You can work the way that it works | A finished product |
| 5. What happens to people when it stops for a day? | They can't go on | A second way from the first day, better support in the contract, or an owner who accepts the gap in writing |
| 6. Could you be somewhere else within a month, and what would that cost? | No, or nobody knows | Plan the way out now, while you choose. If there is none, the owner has to hear that before the yes |
| 7. What will it see? | Personal data | Hand over the least that does the job. Whoever answers for the data has to agree. What the law asks for isn't covered here, so ask the owner |
| 8. Who can run it? | Nobody on your side | A service, or a hosted product (one that runs at its supplier). What you would have to run yourselves is out |

- **"Hard to build" doesn't mean "special".** Sending a message again without sending it twice is hard, and everybody has that problem.
- **"Everybody has it" doesn't mean "harmless".** Contact details are ordinary, and they still need all the protection.

Where each one works best

| Option | Works best when | Doesn't when |
| --- | --- | --- |
| Do without | There are few cases, and a connection costs more than it saves | A rule has to hold while several people work at once |
| Reuse something | It's an ordinary job inside one part, such as time zones. Or one part of the old system is right, and can be taken out | The license doesn't fit, nobody looks after it, it has known holes, or it fails a must |
| A service for one job | It isn't your own work, and a specialist does it better | It would have to make your decisions, or the data may not go there |
| A finished product | You can live with its way of working, and it has passed every must | One must fails. You can't change how a hosted product is built |
| Make it | This is what the software is for, its rules are special, and no product keeps them | The reason is that it's interesting. Meanwhile, the part that matters waits |

How to find out whether a product fits
1. Ask the owner which products they have looked at, and find out what else there is. Give all of them the same questions, with the same facts and on the same day.
2. Put a test beside each must, and run it with made-up data. Take the hardest case, and not the one from the demo. The owner opens the trial account and accepts the terms.

| It has to keep | Try this | It has failed when |
| --- | --- | --- |
| The last place goes to one person | Two people take it at the same moment | Both get a yes, or somebody has to sort it out by hand |
| Nothing is booked or paid twice | Send the same request again. Then break off before the answer comes, and ask what became of it | There are two of them, or nobody can tell |
| Your data comes back | Export everything, also the open cases, and compare it with what you put in | Something is missing, or the sums differ |
| Nobody learns too much | Look at what it stores, shows and records | It wants details that it doesn't need, or doesn't record who looked at them |
| Somebody helps while your customers are there | Ask their support something in your busiest hour, before you depend on it | Nobody answers in time, or all you get is "we received your message" |

3. **One failed must ends it.** A high total doesn't make up for it, and neither does a low price. Compare the rest only between products that passed.
4. A must names the result, and not the way there. When a supplier gets there in another way, try that way too. A person who answers within the hour can be as good as an interface.
5. Write beside each answer how you know it: tried, or read in the terms. What a salesperson or a product page says is neither.
6. Read the terms with the six questions in the architect's `cache/promises/suppliers.md`. A supplier can keep every promise in them while your customers get nothing.
7. Free packages go through the same door. What you take has to meet the same goals as what you make, security too. Whether you may take it at all is in `cache/risk/licenses_of_free_code.md` (project manager, developer).

What each one costs

| | Do without | Reuse | Service for one job | Finished product | Make it |
| --- | --- | --- | --- | --- | --- |
| To start | Nearly nothing | Checking it, and fitting it in | The connection, and a part of your own in front of it | Moving the data, checking that all of it arrived, and learning it | Design, code and tests |
| Each month | Somebody's hours | Updates | A fee that grows with use | A fee, often for each person | Hosting, upkeep and faults |
| When it breaks | - | You repair or replace it | Their support, in their hours, and your second way | The same, for all of the work at once | You repair it |
| To leave | Nothing | One part changes | One part changes | All the data and all the people move again | - |
| You depend on | Whoever does it | Whoever looks after the package | Their price, their changes, their records | The same, and their idea of how you work | Whoever knows your code |

- **The sums for making and for buying hold the same things, for the same time, such as two years:** starting, moving the data, learning, support hours, your own connection, upkeep, and leaving.
- **With a fee for each use, take next year's number.** Ask whether repeats, refunds and failed tries cost something too.
- **Free software isn't free.** Learning, support and updates belong in the sum.
- **Count each amount once.** The price to start doesn't belong in the monthly sum as well.
- **Money back isn't a second way.** Even the whole fee may cover only a small part of what a bad day costs you.
- **Buying is work, too.** The trial, the terms, the connection, the data and the learning are pieces in the plan. "Signed" and "it works for us" are two different things.

What combines, and what clashes
- **A service, and one part of your own in front of it.** Only that part knows the supplier's words, its quirks and its client package. A new supplier then changes one place. A package that one part uses inside doesn't need this.
- **Their words or yours.** If there is one supplier and its words suit you, take them over, as with the accounts of a sign-in service. If they don't, or if two suppliers call the same thing by different names, translate into your own.
- **A finished product, and one careful switch.** There is little left to learn by building. Fix the plan early, and make a trial run on a copy.
- **Clash: a finished product, and one rule that people keep by hand.** Then the rule rests on their care. That's a failed must, unless the owner says yes to exactly that.
- **Clash: your decisions in the tool's settings.** They get lost when you leave, so nobody leaves.
- **Clash: "They'll build that for us."** A supplier isn't a partner because it says so. Ask what it has ever changed for a customer of your size.

What would change the answer
- **A must that failed passes now.** Write it beside the decision, as facts that somebody can check: "We look again when a product refuses the last place to the second person."
- **"What if they triple the price?"** Question 6 has the answer: how long it takes to leave, and what that costs. Know it before you sign.
- **The number of cases grows** until the fee is higher than the cost of making it. Or it shrinks.
- **The rules turn out simpler than you thought.** Then a product can win after all.
- **The supplier changes something:** what it charges for, what an answer means, or which suppliers it uses itself.

The options, what each one gives, costs and rules out, and what would reverse the choice go in section 4 of the HLD. Keep the table with the tests. When the contract renews, somebody can see whether the reasons still hold.

An example: a school wants pupils to sign up for classes. Its musts: the last place goes to one pupil, and siblings come first. Product A has the longest list of features. In the trial, two parents click at the same moment, and both get the last place. It's out. Product B refuses the second one, but knows nothing about siblings. The office would have to check every list by hand, and the owner says no to that. So the team makes the sign-up, and subscribes to a service for the messages. **Now one fact is different:** the school gives up the rule about siblings. Then B wins, and the team builds only the connection.

Then open
- `cache/contracts/component_based.md` for how to qualify a bought or reused part
- `cache/promises/suppliers.md` for a supplier's terms, and the way out
- `cache/practices/update_a_library.md` for a package that has to be kept up to date (developer)
- `subjects/business_rules_and_words.md` to tell what is special from what everybody has (architect)
- `cache/existing/which_one_fits_rewrite_repair_or_replace.md` when the product takes the place of something old
- `cache/deployment/which_one_fits_what_runs_it.md` when you make it: what it's built with, and where it runs
- `cache/existing/which_one_fits_choosing_a_technology.md` when you make it, and the language, the framework or a big library is still open
- `subjects/record_a_decision.md` to write it down (architect)
- `cache/managing/project_management.md` for the purchase, and `subjects/what_it_costs.md` for the sum (project manager)
