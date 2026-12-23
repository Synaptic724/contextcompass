# Answers from your own documents: design version

Purpose
- Decide how the software finds the text that an answer stands on, who may get which text, and what it says when nothing is there.

Use it when
- The owner says "it should answer questions from our handbook", or from the contracts, the manuals, the old tickets.
- People look through a pile of files for an hour, and want an answer in place of a list.
- Somebody says "the model reads a million tokens now, so just give it everything".

Don't use it when
- The answer is a number out of records, such as "How many orders came in last month?" That's a query. A search brings back a few good passages, so it can't count, and it can't say "all" or "none".
- People only want to find the file. A search page does that without a model.
- A few pages answer it, and everybody may read them. Put them into the instructions.

The ways, the plain one first

| Way | Fits when | Where it fails |
| --- | --- | --- |
| A search page, no model | People know what they look for | Nobody puts the answer together |
| The whole text in every request | It fits with room to spare, it seldom changes, and **everybody who asks may read all of it** | Readers with different rights. Answers that need several facts from far apart |
| Search once, then answer | One or two passages answer most questions. Rights differ, or the pile grows | The question uses other words than the files, and one search isn't enough |
| The model searches, reads, and searches again | Questions take several steps | Nobody knows beforehand how long it takes, or what it costs |
| Overview pages next to the search, which a model writes beforehand | Most answers need several documents | Somebody has to keep the pages up to date. Where one document holds the answer, they bring nothing |

Size alone seldom decides. The rights come first, then the number of facts that one answer needs, then the price.

Ask first
- Who may read what? As soon as two people may read different things, the whole text in every request is out.
- Which version counts when two files say different things, and who decides that?
- How fast must each of these show: a new text, a right that somebody lost, a deleted file?
- What happens to somebody who follows a wrong answer? When it's bad, a person reads it first.
- What do people really ask, in their own words? And what do they ask that isn't in the files?
- What's in the pile: scans, drawings, long tables, several languages? A scan is a picture. Until something has read it, nobody can search it or quote it.
- May these texts go to a provider at all? That's in `cache/language_models/a_language_model_inside.md`.

What it costs
- **Count, and don't guess.** Use the provider's counter, on the real files, for the model that you want. A PDF page can cost twice what its words cost, because it's also read as a picture.
- **The whole text** costs its tokens times the input price, for each question. While the questions come close together, it's still in the provider's cache, and costs a small part of that.
- **A search** costs the passages that it hands over, such as 20 passages of 500 tokens. On top comes an index that somebody looks after.
- As of December 2026, a cached text costs 2.5 to 10% of the normal price. It stays in the cache for five minutes to twelve hours, depending on the provider and on what you pay for that. At 5%, 200,000 cached tokens cost as much as 10,000 tokens of passages. When the cache has run out, they cost twenty times as much.
- As of December 2026, the large models of Anthropic, Google and OpenAI take in about 1 million tokens. For Claude, that's some 550,000 words, or 220 to 330 full PDF pages. Above a line, such as 100,000 or 272,000 tokens, some models charge more for the whole request. The providers' pages on models and prices have today's numbers.

How it shapes the parts
- Three parts with a promise each: one reads the files in, one finds passages, one answers. Then you can tell which one was wrong.
- The part that finds knows the rights. The part that answers never gets a passage that this person may not read.
- The index is a copy. It belongs on the design's list of copies, with its own time until a change arrives.
- **Where the index lives** decides how long that takes. In your own database, a document and its passages change in one step, and rights are read live. An index that a provider hosts saves you work. It holds copies of the texts and of the rights, and each one is late in its own way.

Rules
- **Rights are part of the search, and not a filter on its result.** With a filter afterward, somebody with few rights gets two hits in place of twenty. And the number of hits tells them that there is more.
- **Nobody learns that something was held back.** The answer says "I found nothing that you can open". The reason goes into the log.
- **Each source has three times: for a new text, for a changed right, and for a deleted file.** Each change takes its own way into the index. In a hosted index, a changed right can take a day or longer.
- **One version of a document counts.** An old one matches the question just as well as the new one.
- **An answer shows the passages that it stands on,** with title, date and place. The link proves that the passage exists, and not that the sentence follows from it. So the reader has to be able to open it.
- **"Not in the documents" is an answer of its own,** with a next step, such as whom to ask. When the text isn't enough, a model may well give a wrong answer rather than none. In a test, the strongest models of 2024 did that often.
- **Finding and answering each have a target.** A model can't put right what the search didn't bring. And a better search doesn't help when the model reads the passage wrongly.
- **Vectors need the same protection as the files.** These are the numbers that a search by meaning works with, and the text can be won back from them.

What to write in the design
- HLD: which questions it answers, and which it doesn't. The way that was chosen, the plain way beside it, and what would change the choice, such as a second group of readers.
- SDD: one row for each source, with its owner, the version that counts, its readers, its three times, and what can't be read in it, such as drawings.
- Design entries: "<Search> returns only passages that this person may open at that moment." "<Answer> names a passage for each statement, or says that it found nothing."
- The targets: how often the right passage is among those found, how often the answer is right, and how often "not in the documents" is right. Next to them stands the one thing that must never happen, such as a line out of a personnel file.

What to look for in a plan
- Who is asking comes from the login, and goes into the search itself.
- There is a step for each of the three times, and a check that shows that it works.
- Finding is measured apart from answering, and some of the questions have no answer in the files.
- A new model for the vectors means a second index beside the first, unless its maker says that the old vectors still fit.
- Nobody relies on a cutoff in the search score to say "nothing found".

Watch for
- A demo with questions in the words of the files. People ask in other words.
- Questions such as "which of our contracts end this year?" They creep in later, and need a field and a query.
- A file from outside can carry instructions for the model.

Example

A school wants answers for parents and teachers.
- The house rules, 40 pages, the same for everybody: in every request.
- 6,000 letters and minutes, some of them only for teachers: a search that knows who asks.
- "How many days was my child away?" A query on the records, and no document.

A parent asks about a meeting whose minutes are only for teachers. The answer: "I found nothing that you can open. The office can help you." The log says why.

Done when
- Each source has an owner, a version that counts, its readers and its three times.
- The owner has seen the answer for "not in the documents", and knows what a question costs.
- Finding and answering have a target each, and there are real questions to measure them with.

Then open
- `cache/language_models/a_language_model_inside.md` for what the model may decide, and what happens when it's away.
- `cache/language_models/test_a_models_answers.md` to set the targets.
- `cache/language_models/text_from_outside.md` when strangers can put a file into the pile.
- `cache/access/roles_and_rights.md` when nobody has written down who may read what.
- `cache/data/deleting_personal_data.md` when the files hold details about people.
- `cache/language_models/what_it_remembers.md` when it should also know the person again.
