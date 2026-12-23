# A search box: coding version

Purpose
- Build a search that finds what people mean, shows the right hit first, and gives nothing away.

Use it when
- "There should be a box where you can search."
- "She's in there, and it says 'nothing found'." Her name has an umlaut, a typing error or a hyphen.
- The right hit is on page three.
- You're about to write `LIKE '%...%'`, `MATCH` or `to_tsquery`.

## Don't use it when
- People know the number, the day or the status. That's a filter on a column with an index.
- It's one short column with some ten thousand rows, and everybody spells it right. `LIKE '%word%'` is enough. On a desktop, without an index, 200,000 short rows took 12 ms in SQLite, and up to 0.2 seconds in PostgreSQL. Escape the `%` and `_` that people type.
- It's open which database does it. That's `cache/storage/which_one_fits_choosing_a_database.md`. The plain way is the one that you have.
- A model answers whole questions. That's `cache/language_models/answers_from_your_own_documents.md`.

## Twenty questions first
Collect twenty things that people have typed or would type, each with the hit that has to come first. Ask the people who will use it, and look into old mails and logs. Take a name with an accent, typed without it. A number with its hyphen, and without. Half a word, a typing error, two words the other way around, a word that only customers use. Something that isn't there, and something that this person may not see. Users or the owner say which hit is right.

They become a test. Twenty show what's broken. They can't show which of two good settings is better.

## What each one does with them
As of December 2026:

| | PostgreSQL 19, text search | SQLite, FTS5 | OpenSearch 3 |
| --- | --- | --- | --- |
| Several words | All of them | All of them | One is enough, unless you set `and` |
| Half a word | Its beginning, with `:*` | Its beginning, with `*` | The beginning of the last word, with `match_bool_prefix` |
| "shoe" for "shoes" | In the language that you set | English only, with `porter` | In the language that you set |
| A typing error | Not by itself. `pg_trgm` helps | No | With `fuzziness` set to `AUTO`: one from 3 letters on, two from 6 on |
| `u` for an umlaut | With `unaccent` | Yes | With `asciifolding` |
| `ue` for an umlaut | In German stems, since 19 | No | With `german_normalization` |
| A lone bracket, or `AB-1234` | The bracket is an error in `to_tsquery`, and the hyphen isn't. `websearch_to_tsquery` takes both | Both are errors, unless they're quoted | Wrong signs are an error in `query_string`. `match` takes both |

## What it looks like in code
One function for both sides. It works with each database. Add the rules of the languages that your names come from. The Icelandic `\u00f0` and `\u00fe` aren't in it, for example. A Chinese or Japanese name has no spaces, so only its beginning is found:

```python
import re
import sqlite3
import unicodedata

ALONE = str.maketrans({"\u00f8": "o", "\u0142": "l", "\u0111": "d", "\u0131": "i", "\u00e6": "a", "\u0153": "o"})


def fold(text: str) -> str:
    """One spelling for every way to write a word. What is stored and what is typed both go through here."""
    letters = unicodedata.normalize("NFKD", text.casefold().translate(ALONE))
    plain = "".join(letter for letter in letters if not unicodedata.combining(letter))
    german = re.sub(r"(?<![aeiouq])ue", "u", plain.replace("ae", "a").replace("oe", "o"))
    return " ".join(re.findall(r"\w+", german))
```

The search, here with SQLite:

```python
SCHEMA = """
CREATE TABLE customer (id INTEGER PRIMARY KEY, shop INTEGER NOT NULL, name TEXT NOT NULL, number TEXT NOT NULL);
CREATE VIRTUAL TABLE customer_words USING fts5(words);
"""
OF_SHOP = "FROM customer_words JOIN customer ON id = customer_words.rowid WHERE shop = ?"


def save(db: sqlite3.Connection, key: int, shop: int, name: str, number: str) -> None:
    joined = re.sub(r"\W", "", number)  # so that AB1234 finds AB-1234
    words = fold(f"{name} {number} {joined}")
    with db:
        db.execute("REPLACE INTO customer VALUES (?, ?, ?, ?)", (key, shop, name, number))
        db.execute("REPLACE INTO customer_words (rowid, words) VALUES (?, ?)", (key, words))


def find(db: sqlite3.Connection, typed: str, shop: int, most: int = 20) -> tuple[int, list[int]]:
    """How many customers of this shop fit, and the best ones. `shop` comes from the sign-in."""
    query = " ".join(f'"{word}"' for word in fold(typed).split()) + "*"  # the last word may be half typed
    if query == "*":
        return 0, []
    db.create_function("lowered", 1, str.lower)  # SQLite's own lower() only knows A to Z
    rows = db.execute(f"SELECT count(*) OVER (), id {OF_SHOP} AND customer_words MATCH ?"
                      " ORDER BY instr(lowered(name), ?) > 0 DESC, rank, name LIMIT ?",
                      (shop, query, typed.strip().lower(), most)).fetchall()
    return (rows[0][0] if rows else 0), [key for _, key in rows]
```

```python
import difflib


def meant(db: sqlite3.Connection, typed: str, shop: int) -> str:
    """The nearest spelling that brings this shop a hit, or nothing. For some ten thousand words."""
    known = {word for (words,) in db.execute(f"SELECT words {OF_SHOP}", (shop,)) for word in words.split()}
    near = [difflib.get_close_matches(word, known, n=1, cutoff=0.7) for word in fold(typed).split()]
    other = " ".join(found[0] for found in near if found)
    return other if find(db, other, shop)[0] else ""
```

## Rules

| Rule | Why | What breaks without it |
| --- | --- | --- |
| **Both sides go through the same function.** When it changes, all rows go through it again. People see the original | One side alone fits nothing | Half of the names |
| **The exact spelling comes first** | The function makes different names equal | Somebody opens the wrong customer |
| **Names and codes don't go through a language.** In PostgreSQL, that's `simple` | English leaves out "it" and "who". In German, the name Mueller and the word for garbage get one stem | "IT" doesn't find the IT department |
| **Rights stand in the same query as the words,** before the count, the groups and the suggestions | "3 hits" above two of them tells that there's a third | A suggestion shows another shop's customer |
| **What people type is never a query.** Take the words out, and quote them | A hyphen, a star and `NOT` mean something there | An error page for `AB-1234` |
| **The index changes together with the row.** A search server is later, so say how late | People look for what they have just saved | "Nothing found", and they enter it twice |

In PostgreSQL:
- `unaccent()` is refused in an index and in a generated column. Store what `fold` gives you, and index `to_tsvector('simple', words)`.
- With row-level security, the index for words isn't used. All rows that this customer may see get checked. 4,000 took 4 ms. Look at the plan as the application's role.
- `pg_trgm` finds "Schmitd" in "Anna Schmidt", and misses "Meyer" in "Anna Meier". In a short name, one letter changes most of what it compares. In a column with only the last name, `%` just finds Meier.
- A new main version can change the stems. Build the stored words again after it.

In OpenSearch, rights belong into `filter`. A `post_filter` leaves the counts as they were. Above 10,000 hits, the count only means "at least".

When people search for people, send the words in the body (POST). An address gets logged and passed on.

## What "nothing found" shows
1. "Nothing for 'schmitd'", where the hits would be. The words stay in the box.
2. The nearest spelling that brings this person a hit, as a link. Never search for something else without saying so.
3. Each filter that is on, and a way to take it off.
4. What this box searches, such as "names and numbers".

It's the same text when something is there that they may not see. Save the words and the number of hits, without the person. Now and then, read the ones without a hit. There you find the second word for the same thing.

## Tests that prove it

```python
import pytest

PEOPLE = [(1, 7, "Anna M\u00fcller", "AB-1234"), (2, 7, "Bernd Mueller", "AB-1240"), (3, 8, "Dora Schmidt", "S-1")]
QUESTIONS = [("M\u00fcller", [1, 2]), ("mueller", [2, 1]), ("muller anna", [1]),
             ("ab1234", [1]), ("dora", []), ("(", [])]


@pytest.mark.parametrize("typed, right", QUESTIONS)
def test_the_right_hit_comes_first(typed: str, right: list[int]) -> None:
    db = sqlite3.connect(":memory:")
    db.executescript(SCHEMA)
    for person in PEOPLE:
        save(db, *person)
    assert find(db, typed, shop=7) == (len(right), right)
    assert meant(db, "schmitd", shop=7) == ""  # that customer belongs to shop 8
```

## When to push back
- "Like Google." Ask for the twenty questions.
- A search server for a few thousand rows. Show what the twenty give in the database that you have.
- One box over everything, and people have different rights. Ask first who may find what.

## Done when
- All twenty come first, or the ticket says which ones don't, and why.
- A stranger's row shows in no hit, no count and no suggestion.

## Then open
- `cache/slow_or_stuck/slow_queries.md` when it's slow
- `cache/storage/cqrs.md` when a search server gets a copy, and `cache/access/many_customers_in_one_system.md` for the rights
- `subjects/structure_a_screen.md` when hits show while people type
- `cache/data/deleting_personal_data.md` for names in the saved searches
