# Stored answers (caching): design version

Purpose
- Settle how old each answer may be, who would notice, and what people get when none is stored, before somebody adds a cache.

Use it when
- "Can't we just cache it?"
- A developer shows that people wait because the same answer is worked out again and again.
- People see an old price or an old status, and nobody ever decided that they may.
- The design has a cache or a network of copies (CDN), and no age beside it.

Don't use it when
- The wait has a smaller repair, such as an index. The developer measures first.
- One group of readers needs a form of its own, or a search. That's a read model (`cache/storage/which_one_fits_separate_reads_and_writes.md`).
- Nearly everybody asks something different. Then hardly any answer is used twice.

Ask first

| Ask the owner | What the answer decides |
| --- | --- |
| "What happens when somebody acts on an answer that's five minutes old?" | The age. In a list, an old price is a nuisance. At the checkout, it costs money |
| "Who would notice, and how?" | If nobody can, the design needs a check that compares some answers with the source |
| "Is it the same for everybody?" | What it depends on: the person, the customer, the language, a price group |
| "When you change something yourself, how soon do you have to see it?" | Whether a change clears the answer, or the time alone is enough |
| "When the source is down, is an old answer better than none?" | A second, longer limit, or an honest "not available" |
| "Is anything in it about a person?" | It's one more copy to protect, and to delete (`cache/data/deleting_personal_data.md`). What a law asks for isn't covered here. Ask the owner |

What it costs
- After each change, some people see the old answer for a while. That's the price, and only the owner can agree to it.
- In the program's memory, it costs nearly nothing. But with several copies of the program, two people can see two answers.
- A shared store is one more system, with a bill and outages of its own.
- What a browser or a network of copies keeps can't always be taken back.
- The system gets used to it. After a year, the source can't carry the full load any more, and nobody knows.

How it shapes the parts
- **The part that is the home of a fact says how old its answers may be.** The other parts store none of them on their own.
- **Two ways keep an answer true enough.** The time alone is the plain way: the answer is wrong for that long, and no longer. When each change clears it too, it's fresher. But then every way in has to do that, also the import and the admin screen.
- **The promise is about what people see.** The ages in the program, in the network of copies and in the browser can add up.
- **Whoever has just changed something gets the answer from the source.** Otherwise, they change it a second time.
- **People who only read without a connection** get a stored copy, with its age on it. When they also change something there, that's another subject (`cache/data/copies_that_meet_again.md`).
- **A right that's taken away counts at once.** So it's checked before a stored answer is given out, and not only when it's stored.

Rules
- The developer has these rules in the same words.
- **Whatever decides asks the source.** A stored answer was right once.
- **The question holds everything that changes the answer:** who asks, for which customer, in which language. Otherwise, one person gets the answer of another.
- **Every stored answer has an end,** also when a change clears it. Somebody forgets a change, or crashes before the clearing.
- **"There is none" and "nobody knows" are two answers.** Otherwise, an outage shows "no orders".
- **It works with an empty store, only slower.** One day it's empty: after a release, an outage, or a mistake.

What to write in the design
- In the design entry of the part that owns the fact, one row for each answer. In a shop:

| Answer | May be old for | Depends on | Cleared by | When the source is down |
| --- | --- | --- | --- | --- |
| Price in a list | 1 minute | Price group | Each change of a price | The old one, for up to 10 minutes |
| Price at the checkout | Never | | | "Please try again in a moment" |
| Stock, as shown | 5 minutes | | Time alone | The old one, with its age |

- The promise in the words of the people who use it: "A new price shows within a minute." No product, and no setting.
- Who notices when it's broken.

What to look for in a plan
- A cache that the design doesn't have. A library, a proxy or one header is enough.
- Something that depends on who asks, in a place that many people share.
- Only the usual way in clears the answer. The import, the script and the admin screen aren't mentioned.
- Nothing about the day when the store is empty or gone, and no test with it switched off.

Watch for
- "Real time" beside a cache. One of the two isn't true.
- A cache that hides a slow question. Ask how much the source can carry alone.
- A sum on one page and its parts on another, stored at different moments. Then they don't add up.

Done when
- The owner has agreed to an age for each answer, and knows what people get when none is there.
- Somebody would notice an answer that's too old, and you can say who.

Then open
- `subjects/goals_that_can_be_checked.md` when nobody can say how fast is fast enough
- `cache/storage/cqrs.md` when a stored answer turns into a read model
- `cache/access/many_customers_in_one_system.md` when several customers share the store
- `cache/running/monitoring.md` for who notices
