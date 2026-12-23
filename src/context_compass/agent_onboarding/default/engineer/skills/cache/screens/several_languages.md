# Several languages: coding version

Purpose
- Write, choose and show text so that it's right in each language, also in those that nobody on the team can read.

Use it when
- "Can we have it in Spanish, too?"
- The screen says "1 items", or your code puts a sentence together from pieces.
- A button is cut off in German, or an Arabic page hangs to the wrong side.
- A list of names has everything with an accent at the end.
- Somebody gets a mail in the wrong language, or sees `cart.empty` where a text should be.

Don't use it when
- The design says that it stays in one language. Then text in the code is fine. Still write whole sentences, because that costs nothing.
- The question is which moment or which amount is meant. That's `cache/data/times_and_time_zones.md` and `cache/data/money_and_currencies.md`.

What it looks like in code

| Not this | This | Why |
| --- | --- | --- |
| `"You have " + n + " items"` | One text with a named place: `{count} items in your cart` | Other languages need another order of words |
| `The {thing} was deleted` | A sentence for each thing: "The order was deleted" | The words around a noun change with it |
| One text "Open" for a button and for a status | `order.open_button` and `order.status_open` | One is a verb. The Spanish "on" can be twelve different words |
| `if count == 1` | The library picks the form | Polish and Russian have four forms, Arabic has six, Japanese has one |
| "One item in your cart" for the form `one` | `{count} item in your cart` | In French, `one` is also 0 and 1.5. In Russian, it's also 21 |

A check for every translation, whoever made it. The forms that a language needs come from your library's plural data, such as `Intl.PluralRules` in JavaScript, and never from a list of your own:

```python
import re

PLACES = r"{\s*(\w+)\s*[,}]|<(/?\w+)"  # {count}, {count, number}, and the marks of a link, <a> and </a>

def faults(source: dict[str, dict[str, str]], target: dict[str, dict[str, str]], forms: set[str]) -> list[str]:
    """Each one maps the name of a text to its plural forms. `forms`: those of the target language."""
    found = [f"{name}: missing" for name in source.keys() - target.keys()]
    for name in source.keys() & target.keys():
        wanted = forms if len(source[name]) > 1 else {"other"}
        if set(target[name]) != wanted:
            found.append(f"{name}: needs {sorted(wanted)}")
        places = set(re.findall(PLACES, source[name]["other"]))
        found += [f"{name}.{form}: empty, or other places" for form, text in target[name].items()
                  if not text.strip() or set(re.findall(PLACES, text)) != places]
    return sorted(found)
```

A made-up language shows what isn't ready yet, long before the first translation:

```python
import re

ACCENTS = str.maketrans(
    "aceinouyACEINOUY",
    "\u00e1\u00e7\u00e9\u00ed\u00f1\u00f3\u00fa\u00fd\u00c1\u00c7\u00c9\u00cd\u00d1\u00d3\u00da\u00dd")


def pretend(text: str) -> str:
    """A made-up translation: other letters, longer, in brackets. Places and marks such as <a> stay as they are."""
    pieces = re.split(r"({[^{}]*}|<[^<>]*>)", text)
    changed = "".join(p if p[:1] in ("{", "<") else p.translate(ACCENTS) for p in pieces)
    longer = len(text) if len(text) <= 20 else len(text) // 3
    return f"[{changed} {'~' * longer}]"


assert pretend("Hi {name}") == "[H\u00ed {name} ~~~~~~~~~]"
```

Rules for a text
1. **One text is one whole sentence with named places.** A link stays inside it as a marked part. In pieces, nobody can put the words in their order.
2. **Put only names, numbers and dates into a place, never a noun.** When you can't avoid it, write "Printer: off" instead of a sentence.
3. **`other` is always there, and each form keeps the number.** A text of its own for zero is fine in every language.
4. **A choice stands outside, and whole sentences inside.** Ask for a gender only when you need it, and give `other` a sentence that fits everybody.
5. **A new meaning gets a new name.** With the old name, the old translations stay, and they're wrong. A corrected typo keeps its name.
6. **Each text has a note for the translator** when it has places, is a single word, or has little room: where it stands, what goes into the places, how long it may be.
7. **Look out for a straight apostrophe right before a `{`** in the format of ICU, as in the French `l'{name}`. It switches the place off, and people read `{name}`. Use the typographic one in text.

Rules for what the library does
- **Numbers, dates, percent signs and lists come from it,** with the language and the country of the person. 3 February is 2/3 in the USA and 3/2 in Britain, so write the month as a word where a mistake would hurt.
- **Never read or compare a formatted text.** French numbers have a special narrow space in them, and the data behind them changes. In October 2026, Vietnamese got a second plural form. A server and a browser can also have different data, so format in one of the two.
- **Sort by the rules of the language.** Without them, all capitals come first, and letters with accents last. German has the A with dots next to A, and Swedish has it after Z. Let the database do it with a collation for that language, or the browser with `Intl.Collator`. To find a name that is written in another way: `cache/storage/search_box.md`. In Python, `sorted()` goes by the value of the characters, and `locale.setlocale` changes the whole program, so a server can't use it.
- **Don't change capitals, and don't cut by length.** Turkish has two kinds of i. What people see as one sign can be five characters.

Which language somebody gets, in this order
1. The one in the address of the page. Never send anybody away from it.
2. What they chose before. It's saved with the person, or in a cookie.
3. On the first visit only: what the browser asks for (`Accept-Language`). Safari sends one language only, and Chrome has announced the same, so don't count on a second-best in it. The answer then needs `Vary: Accept-Language`, or a store in between hands it to the wrong people. Some of these stores ignore that by default (`cache/storage/stored_answers.md`).
4. The one that the design names.

- Never go by the country of the connection.
- Each page has a way to switch, which stays on the same page. Each language is written in its own words, such as "Deutsch". No flags, because they stand for countries.
- **Mail and background jobs take the language that is saved with the person who gets them,** and not the one of the request that set them off.
- **A program never reads a text.** Errors travel as a type with values, and become a sentence where a person reads them.

When a text is missing
- Take the nearest language, and at last the one that all texts were written in. Cutting off the end of the code isn't enough: Mexican Spanish goes to Latin American Spanish first, and traditional Chinese never goes to simplified Chinese. A good library knows these "parent locales". The design says for which texts another language isn't allowed.
- Mark that part with its real language (`lang`), so that a screen reader takes the right voice.
- Never show the name of a text, and never nothing. Count what is missing.

On the page
- **Room:** up to 10 letters of English can become two to three times as long, a paragraph about 1.3 times. So no fixed widths, and no text in pictures. German builds long words that don't break. Thai, Hindi and Arabic need more height.
- **Right to left:** `dir="rtl"` stands on the `html` element, next to `lang`. Style rules say `start` and `end`, not left and right. Mirror back and next and a progress bar, but no logo, clock or check mark.
- **Text that people typed** gets `dir="auto"`, and its language is saved with it. Otherwise a number beside an Arabic name jumps to the other side.
- **The browser's own messages** for a wrong field come in the browser's language, not in that of the page. Write your own.
- **Names of people:** one field for the full name, and if you need it, "What should we call you?". Allow one-word names, spaces, hyphens and apostrophes, and keep the capitals as they were typed.
- **Search engines:** each language has its own address for each page. Each version names all versions with `hreflang`, itself too, with full addresses. When two pages don't point at each other, it's ignored. It's `en-GB`, never `UK`.

When a model translates
1. Give it all texts of a screen at once, with the notes, a list of fixed words, how formal it is, and the room. Alone, "Open" can't be translated.
2. Run `faults` on what comes back.
3. Let a second model look for mistakes. As of 2026, even the best one misses some, and reports some that aren't there. It's a help, and not the gate.
4. Somebody who speaks the language reads what is about money, rights or safety, and the first screen. Write down which texts nobody has read.
5. Put `translate="no"` on names and codes. Try the page once with the browser's own translation. It changes the text behind the framework's back, and some screens have crashed on that.

Steps
1. **Plan.** Take the library that your framework already has, such as i18next, a library for ICU messages, or `gettext`. MessageFormat 2 is a stable standard, but as of December 2026 no browser has it built in.
2. **Build.** Take all texts out of the code, also from mails, errors and files for printing. Switch the made-up language on, and go through every screen.
3. **Hand over.** Say which languages are complete, which texts no person has read, and who has to look.

Tests that prove it

| Claim | Test |
| --- | --- |
| No translation is broken | `faults` for each language, with every change |
| Every text can be translated, and has room | Go through the screens with `pretend`. No brackets: it's still in the code. Two pairs in one sentence: it's in pieces. No closing bracket: it's cut off |
| Right to left works | The same with `dir="rtl"`. What stays on the wrong side has a left or a right in its style |
| Plural forms are right | 0, 1, 1.5, 2, 5, 11, 21 and 1,000,000 |
| Everybody gets their language | A first visit, a choice, a link from somebody else, a mail that another person set off |

When to push back
- "We translate later", while sentences are built from pieces now. Show the made-up language on one screen.
- The design wants flags, or sends people to a language by their country.
- A language in which only the menus are translated. People find a page that they can't read.

Done when
- The made-up language leaves no text without brackets, and nothing is cut off.
- `faults` runs with every change, and is empty for each language that people can choose.
- The handover names what no person has read.

Then open
- `cache/data/times_and_time_zones.md` and `cache/data/money_and_currencies.md` for what is behind a date or an amount.
- `cache/contracts/api_design.md` for errors as a type with values.
- `cache/screens/how_it_looks.md` for the room and the narrow window.
- `cache/language_models/text_from_outside.md` when a model translates what strangers wrote.
