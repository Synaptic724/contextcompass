# Several languages: design version

Purpose
- Settle what has to be right in every language before the first text is written, so that the second language isn't a rebuild.

Use it when
- Somebody says "later maybe in French, too", or the people who will use it don't all read the same language.
- The software goes to another country.
- The owner wants a model to translate it.

Don't use it when
- There is one language, and the owner says that it stays so. Write that down as a decision, with what would change it.
- Only the money or the time zone is different. That's `cache/data/money_and_currencies.md` and `cache/data/times_and_time_zones.md`.

Ask first

| Ask the owner | What the answer settles |
| --- | --- |
| "Which languages, in which order, and when? Is one of them written from right to left?" | How much has to be ready now. Right to left turns every screen around |
| "Is it about the language or about the country?" | They are two facts. Somebody can read French and live in Canada. Dates, prices and rules follow the country |
| "Who translates, who reads it afterward, and whom do people tell when it's wrong?" | A person, a service or a model. In each case, somebody has to be able to read it |
| "Which texts must never be wrong?" | Money, rights, safety, contracts. They wait for a person. Which language counts for a contract is a legal question. It isn't covered here, so it goes to the owner |
| "A new text is ready, and its translation isn't. Does the release wait?" | Whether people sometimes see another language, and in which texts never |
| "How do we speak to people, formal or friendly?" | One answer for each language |
| "What else do people get from us: mails, invoices, help, calls?" | All of it needs that language. Otherwise, people get stuck after the first mail |
| "Do users write texts that others read?" | Whether they're shown as they are, or translated, and marked as such |
| "Do people come from a search engine?" | Each language needs its own address for each page |

What it costs
- **Before the first text, nearly nothing:** whole sentences, a name for each text, room for longer words, the language saved with the person.
- **Later, a rebuild:** sentences in pieces, narrow buttons, "left" and "right" in every style rule, texts inside the business rules.
- **From then on, every new text is work in each language.** A model makes the translating cheap. The reading stays.

How it shapes the parts
- **The language and the country belong to the person, and are saved there.** Mail and background jobs take the language that is saved with the person who gets them, and not the one of the request that set them off.
- **A program never reads a text.** Errors travel as a type with values, and become a sentence where a person reads them.
- What people wrote keeps its own language beside it. Nobody can tell it for sure later.
- A person's name is one field. Not everybody has a first and a last name.

What to write in the design
- In the HLD: the languages and their order. How somebody gets theirs, and how they change it. What they see when a text is missing. Who translates, and who reads. Which texts wait for a person. How formal it is. A short list of words that are always translated the same way, or never.
- In a part's design entry: which texts it sends, to whom, and in whose language.
- What would make you look again, such as the first language that is written from right to left.

What to look for in a plan
- Each text is a whole sentence with named places, and the library picks the plural form.
- A made-up language, longer and with strange letters, is there from the first screen on.
- The plan says by which language's rules a list is sorted.
- Nobody is sent to a language because of their country, and there are no flags in the list.

Watch for
- **"Just translate the file."** A file full of single words can't be translated well by anybody. "Open" can be a verb or a status.
- **A language that covers only the menus.** People trust it, and get stuck at the first message.
- A model is weaker in languages with fewer texts. Ask for a reader there first.

Done when
- The owner has answered who reads the translations, and what happens when one is missing.
- The design names the texts that wait for a person.
- The first screen can be built so that a second language only adds texts.

Then open
- `cache/screens/how_it_looks.md` because longer words change the look.
- `cache/contracts/api_design.md` for errors as a type with values.
- `cache/language_models/a_language_model_inside.md` when the software itself translates while people use it.
- `cache/risk/outside_rules.md` when a law or a contract asks for a language.
