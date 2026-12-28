# Answers from your own documents: coding version

Purpose
- Build the search, the rights and the updates under an answer, and find out which half is wrong when the answer is.

Use it when
- The answer is wrong or says "I don't know", and the right text is in the files
- Somebody got an answer out of a file that they may not open, or out of one that was deleted last week
- You cut documents into pieces, fill an index for a model, or add a new kind of file
- You change the embedding model, which turns a text into numbers (a vector) for a search by meaning

## Don't use it when
- The design hands over the whole text. Then there's no index. Put the documents first and the question last, count the tokens, and check the quotes as below.
- The question is about records, or about "how many". Write a query, and give it to the model as a tool.
- People type words, and want a list of hits. That's `cache/storage/search_box.md`.

## What it looks like in code
The samples belong together. The word search is the one in SQLite. A document goes in as a whole, and an old version goes out as a whole:

```python
SCHEMA = """
CREATE TABLE document (id TEXT PRIMARY KEY, title TEXT NOT NULL, version TEXT NOT NULL);
CREATE TABLE may_read (document TEXT NOT NULL, team TEXT NOT NULL, PRIMARY KEY (document, team));
CREATE VIRTUAL TABLE piece USING fts5(words, document UNINDEXED);
INSERT INTO piece (piece, rank) VALUES ('secure-delete', 1);  -- needs SQLite 3.42. Or deleted words stay in the index
"""
```

```python
import sqlite3
from collections.abc import Mapping, Sequence


def put_in(db: sqlite3.Connection, document: str, title: str, version: str, sections: Mapping[str, str]) -> None:
    """Swap the whole document in one step. Each piece says where it comes from, so it makes sense alone."""
    with db:
        db.execute("DELETE FROM piece WHERE document = ?", (document,))
        db.execute("INSERT OR REPLACE INTO document VALUES (?, ?, ?)", (document, title, version))
        for heading, text in sections.items():
            words = f"{title}, {version}\n{heading}\n{text}"
            db.execute("INSERT INTO piece (words, document) VALUES (?, ?)", (words, document))


def by_words(db: sqlite3.Connection, question: str, teams: Sequence[str], most: int) -> list[int]:
    """The best pieces that these teams may read. The teams come from the login, never from the model."""
    words = " OR ".join('"' + word.replace('"', '""') + '"' for word in question.replace("\0", " ").split())
    if not words:
        return []
    rows = db.execute(
        "SELECT rowid FROM piece WHERE piece MATCH ? AND document IN (SELECT document FROM may_read"
        f" WHERE team IN ({', '.join('?' * len(teams))})) ORDER BY bm25(piece) LIMIT ?",
        (words, *teams, most))
    return [row[0] for row in rows]


def merged(lists: Sequence[Sequence[int]], most: int) -> list[int]:
    """Add up places, not scores, because the scores of two searches can't be compared."""
    points: dict[int, float] = {}
    for found in lists:
        for place, piece in enumerate(found, start=1):
            points[piece] = points.get(piece, 0.0) + 1 / (60 + place)
    return sorted(points, key=lambda piece: points[piece], reverse=True)[:most]
```

- Each word stands in quotation marks. Otherwise a hyphen or an asterisk in a question breaks the query.
- `secure-delete` cleans only the index. The deleted text still stands in the database file, unless the connection that deletes has run `PRAGMA secure_delete = 1` first.
- In SQLite, the smallest `bm25` number is the best. In most other word searches, it's the largest.
- `merged` joins this list with one from a search by meaning. Both have the rights inside.
- The number of a piece is good for one request. After `put_in`, the same number can belong to another text. For a link or the log, keep the document, the version and the heading.
- When the model starts the search by itself, `teams` still comes from your code, and the number of searches has a limit.

Before an answer goes out, look for its quotes:

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Claim:
    text: str
    piece: int
    quote: str


def without_proof(claims: Sequence[Claim], given: Mapping[int, str]) -> list[Claim]:
    """The claims whose quote doesn't stand in the piece that they name. `given` is what this request held."""
    return [claim for claim in claims if not claim.quote or claim.quote not in given.get(claim.piece, "")]
```

## Rules
- **Rights are part of the search, and not a filter on its result.** A filter afterward leaves two hits of twenty, and the count tells that there is more. Look whether your vector index really does it inside. With an HNSW index, pgvector filtered afterward before version 1.0 (December 2026), unless `hnsw.iterative_scan` was on. Now it goes on looking, up to about 20,000 rows, so somebody with few rights can still get too few hits.
- **Rights count for each piece.** The search sees the piece, and not the file that it came from. And a public file can hold one private page. When the index is another system, its rights are a copy, and can be a day old or older. Then check the hits against the source once more, before they go to the model.
- **Nobody learns that something was held back.** "There is nothing" and "not for you" are the same text, without a title and without a count.
- **Each source has three times: for a new text, for a changed right, and for a deleted file.** Build a path for each one, and compare source and index every day. In a hosted index, a removed file can still come back for a while.
- **Replace a document as a whole, in one step.** The old pieces match the question just as well as the new ones.
- **Start with words, and add meaning when your questions show the need.** Words find codes, names and numbers, and need no model. They miss other wordings and other languages. A search by meaning finds those, and misses codes. In one published test (2024), the right piece was missing from the first 20 in 5.7% of the cases with meaning alone. With words too, and a line of context that a model had written for each piece, it was 2.9%. With a second ranking of the hits, it was 1.9%.
- **Each piece makes sense alone.** "Sales rose by 3%" is worth nothing without the company and the year. So the title, the date and the headings above go in front. Cut at headings and paragraphs. A long table gets its header row again in each piece. Start with a few hundred tokens. If that's too little to answer from, search in small pieces, and hand over the section around the hit.
- **Questions and documents go through the same embedding model, each with its own setting if the model has one.** Vectors of two models don't fit together, unless the maker says that they share one space. Nothing fails then. The search just brings nonsense. Look up the length limit too. At least one large provider cuts off the rest without a word.
- **A word search needs settings for each language.** Endings and small words differ, and the common stemmer `porter` is for English only. When questions and files are in different languages, only meaning can match them. Measure that pair.
- **"Not in the documents" is an answer of its own.** Allow it in the instructions, and give it a field in the result. An empty search is a normal result, and not an error. A cutoff in the search score can't decide it, because it also throws good hits away. When the text isn't enough, a model may well give a wrong answer rather than none. In a test, the strongest models of 2024 did that often.
- **An answer shows the passages that it stands on.** The model names the number of the piece and quotes it, and your code checks both. Some providers do that for you. It proves that the passage exists, and not that the sentence follows from it.
- **Vectors need the same protection as the files.** The text can be won back from them. So lock, back up and delete them like the files.

## Find out which half is wrong
Take one wrong answer, and go down this list. Repair the first place that fails.

| Look | When it fails |
| --- | --- |
| 1. Is the sentence there as text? Open what was read out of the file, and not the file | Reading in: a scan, a picture, a table that was split at the end of a page, a file that never arrived |
| 2. Is it whole in one piece, and does the piece say what it's about? | Cutting |
| 3. Does the search bring that piece for this person? In the test place, try it with and without the rights | Found only without them: the rights, or an old copy of them. Never found: other words, another language, or too few hits |
| 4. Was the piece in the request that went out? Look into the log | Something between the search and the request cut it off |
| 5. Hand the model only this piece and the question. Is the answer right now? | Still wrong: the instructions, or the model. Right: there was too much around it, or two pieces contradicted each other |

When no file holds the answer, and one came anyway, the answering half is wrong.

## Steps
Plan
1. List the kinds of files, and read in the worst one of each: a scan, a table over two pages, a slide.
2. Collect questions, each with the piece that answers it. Take some in other words, with a code, in each language, and some without an answer.

Build
3. Rights, replacing and deleting come first. Better hits come after.
4. Measure how often the right piece is among those handed over. Change one thing at a time: the pieces, words and meaning, a second ranking, or how many you hand over. In the test above, 20 did better than 5 or 10.
5. Log which pieces, in which version, were handed over. Without that, nobody can take step 4 of the list above. What else a log may hold is in `subjects/errors_and_logs.md`.
6. For a new embedding model or another way of cutting, fill a second index beside the first. Compare, switch over, and delete the old one.

Hand over
7. For "Running It": how to fill the index again and how long that takes, how one document goes out, and how to see that source and index agree.
8. On the live system, filling it again takes the owner's yes, or a line in `live_system.md`.

## Tests that prove it
`db` is a fixture with the schema in it.

```python
def test_old_text_and_strangers_stay_out(db: sqlite3.Connection) -> None:
    put_in(db, "d1", "Vacation rules", "2025", {"Carrying days over": "Until 31 March"})
    put_in(db, "d1", "Vacation rules", "2026", {"Carrying days over": "Until 30 June"})
    db.execute("INSERT INTO may_read VALUES ('d1', 'staff')")
    assert by_words(db, "March", ["staff"], 20) == []
    assert by_words(db, "vacation", ["visitors"], 20) == []
    assert len(by_words(db, 'vacation "June" -*?', ["staff"], 20)) == 1
```

- Take a right away, and delete a file. Measure how long each one still shows, also in stored answers.
- Ask about the last row of a long table.
- Ask something that no file answers, while a similar text is there.

## What a break looks like

| What you see | What is wrong |
| --- | --- |
| Fewer hits than you asked for, and only for some people | The rights are checked after the search |
| Part numbers and error codes aren't found | The search goes by meaning alone |
| Ten hits that say the same | Several versions, or pieces that overlap |
| Good yesterday, nonsense since the new model | Two kinds of vectors in one index |
| "And on weekends?" brings anything but that | A follow-up went into the search as it was. Make a full question of it first |

## When to push back
- The design hands the whole text to everybody, and two readers have different rights. Show the question that gets it out.
- It wants "all contracts that end this year" from a search. Show how many are missing. Offer a field that is filled when a file is read in, and a query.
- It promises "at once", and the index is hosted. Bring the measured time.

## Watch for
- A stored answer that the next person gets. It carries the rights of the first one.
- Text in a file that speaks to the model.
- Files that nobody owns. They stay in the index forever.

## Done when
- Somebody without the right gets nothing, and you have seen it.
- An old text is gone within its time from the index, the vectors and the stored answers.
- The ticket has both numbers: how often the piece was found, and how often the answer was right.

## Then open
- `cache/language_models/test_a_models_answers.md` to judge the answers themselves
- `cache/language_models/tools_for_a_model.md` when the model starts the search, or needs a query
- `cache/language_models/text_from_outside.md` when strangers can put a file in
- `cache/access/roles_and_rights.md` for how rights are stored and asked for
- `cache/storage/stored_answers.md` before you keep an answer
- `cache/data/deleting_personal_data.md` when the files hold details about people
