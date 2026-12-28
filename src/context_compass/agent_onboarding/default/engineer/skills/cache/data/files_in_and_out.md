# Files in and out: coding version

Purpose
- Read a file that another program or a customer sends, and send one, so that no row, letter, zero or cent changes without anybody noticing.

Use it when
- "The customer sends us a CSV every night. In column F it says 1.234,50."
- "It ran, and the last 300 customers are missing." Or the file comes again, with three corrections.
- A name has two odd signs where its umlaut was. Or two names look the same, and the program says that they differ.
- "In Excel, the article numbers in our export are wrong."
- You are about to write `open(path)` without `encoding=`, or to let a library find out the format.

## Don't use it when
- You load the file once, by hand. That's `cache/practices/scripts_run_by_hand.md`. The rules below on characters and numbers still hold.
- Anybody can send it, such as through a form. Open `cache/risk/files_from_strangers.md` first.
- Both programs are yours, and change together. Send JSON, with long codes as text. It says by itself what is a number.

Most files need no big method. One with groups in it needs `cache/data/data_centered.md`, and several steps need `cache/processing/pipes_and_filters.md`.

## What it looks like in code

**One page comes first,** agreed with whoever makes the file. It stands on the design ticket:

| It says | Such as |
| --- | --- |
| Which program makes the file, and who answers for it | Their warehouse software. The name is in the private folder |
| Characters, separator, numbers, days | UTF-8, semicolon, `1.234,50`, `2027-03-01` |
| The columns, and which one names the thing | `customer;name;limit`. `customer` is a code with zeros in front |
| Everything, or only the changes? What does a missing row mean? | Everything. When a customer is missing, ask |
| How you see that it's complete, and how an empty day looks | The last line has the count, such as `end;0` |
| For which day it is, and which try | 1 March 2027, number 2 |

This reads such a file. Columns, a count or an amount that don't fit the page are refused. Give your codes a pattern too, like `AMOUNT`. Here, `123` would pass for `00123`, and so would a code with a space behind it:

```python
import csv
import io
import re
from collections import Counter
from decimal import Decimal

COLUMNS = ["customer", "name", "limit"]
AMOUNT = re.compile(r"-?[0-9]{1,3}(\.[0-9]{3})*,[0-9]{2}")


class FileRefusedError(ValueError):
    """The file as a whole can't be trusted. Nothing from it is used."""


def read_limits(raw: bytes) -> tuple[dict[str, Decimal], list[str]]:
    """Return the limit of each customer, and a reason for each row that was refused."""
    try:
        reader = csv.reader(io.StringIO(raw.decode("utf-8-sig"), newline=""), delimiter=";", strict=True)
        rows = [(number, row) for number, row in enumerate(reader, start=1) if row]
    except (UnicodeDecodeError, csv.Error) as error:
        raise FileRefusedError(f"not in the agreed form: {error}") from error
    if not rows or rows[0][1] != COLUMNS:
        raise FileRefusedError("other columns than agreed")
    if rows[-1][1] != ["end", str(len(rows) - 2)]:
        raise FileRefusedError("the last line is missing, or its count is wrong")
    body = rows[1:-1]
    times = Counter(row[0] for _, row in body)
    taken: dict[str, Decimal] = {}
    refused: list[str] = []
    for number, row in body:
        if len(row) != len(COLUMNS):
            refused.append(f"row {number}: {len(row)} cells")
        elif not row[0] or times[row[0]] > 1:
            refused.append(f"row {number}: no customer, or one that is there twice")
        elif not AMOUNT.fullmatch(row[2]):
            refused.append(f"row {number}: the limit isn't written like 1.234,50")
        else:
            taken[row[0]] = Decimal(row[2].replace(".", "").replace(",", "."))
    return taken, refused
```

It refuses a new column too, because a new "currency" changes every amount. When the page allows new ones, find yours by name, and tell somebody.

**Nobody knows the characters?** UTF-8 can prove itself, because other bytes hardly ever fit it. The old sets can't. Each of them reads nearly any file, and shows wrong letters. With only English letters in it, a file proves nothing. So take a word that must be in there:

```python
def sets_that_show(raw: bytes, word: str) -> list[str]:
    """The character sets in which this word is in the file. Take one with an umlaut, or the euro sign."""
    found = []
    for name in ("utf-8-sig", "utf-16", "cp1252", "iso8859-15", "cp1250", "cp850", "mac-roman"):
        try:
            if word in raw.decode(name):
                found.append(name)
        except UnicodeDecodeError:
            continue
    return found
```

When several are left, take another word. Then write the answer on the page, and don't search again every night.

**Who reads the file that you send?** A program and a person need two files:

| | A program | A person with a spreadsheet |
| --- | --- | --- |
| Form | CSV, by the page | `.xlsx`, with codes as text cells. In a CSV, Excel drops zeros in front, and saves a code of 12 digits or more as `4.00638E+12`. Quotes don't prevent it, and `="00123"` spoils the file for every program |
| Characters | `utf-8` | For a CSV `utf-8-sig`. Without the mark at the beginning, a double click shows wrong letters |
| Amounts and days | `1234.50`, `2027-03-01` | Number and date cells. In a CSV the way their country writes them, with a semicolon where the comma is the decimal sign |
| Typed text that begins with `=`, `+`, `-`, `@`, a tab or a line break | Leave it. A mark would end up in their data | It can run as a formula, and send data away. XlsxWriter's `write_string()` keeps it as text. Its `write()` and openpyxl make a formula of `=`. In a CSV, put `'` in front. It can be gone once somebody has saved the file in Excel |

## Rules
- **Never guess the form from the values, and never repair what doesn't fit.** Why: `1.234` is a thousand to them and one to you, and `Decimal` takes it. Breaks: `csv.Sniffer` cuts `1;1,50` at the comma. pandas makes 123 of `00123`, and nothing of the country `NA`, unless you say `dtype=str, keep_default_na=False`.
- **Name the character set, and read strictly.** Why: a wrong set mostly gives no error. `utf-8-sig` reads files with and without the invisible mark (BOM). Breaks: `errors="ignore"` loses letters for good, and `latin-1` as a way out never fails, so nobody hears of it. Without `encoding`, Python takes UTF-8 since 3.15, and took the computer's own set before. An update then changes what you read and what you send.
- **Ask whether the file is complete before you use a row.** Why: one that was cut off ends like any other. Breaks: 300 customers count as gone. A count from somewhere else misses a cut in the last number, where `1250` turns into `12`. A last line or a checksum finds it. When the sender has neither, wait until the size stays the same, and hold a file that is much shorter than the last one.
- **Count rows with a strict reader, and never lines.** Why: a cell can hold a line break. Breaks: one lone quote swallows everything up to the next one. In a trial, 88 of 20,000 rows were gone without an error, and `strict=True` found it. In PostgreSQL, `HEADER` skips the first line unread, and `HEADER MATCH` compares the names.
- **A code is text, even when it's all digits.** Why: `00123` and `123` can be two articles. When a short one comes, refuse it. Fill in zeros only when the page says how long each code is.
- **Each row ends as taken, unchanged or refused with a reason, and these add up to the count.** Otherwise rows vanish, and nobody notices. How much one bad row holds up is in the design: itself, its group or the file (`subjects/errors_and_logs.md`, step 2). Write "row" to the customer. A spreadsheet counts rows, and an editor counts lines.
- **A missing row ends something only when the page says that the file is everything.** Otherwise a gap in their export ends customers who are still there. When many are missing at once, hold the file and ask. The design says how many that is. An empty day or group has to be in the file too, or nobody can tell it from a lost one.
- **The same file twice changes nothing, and a corrected one takes the place of the first.** Why: files get sent again, by a job and by hand. The day that it's for and the sender's number tell the two apart. The name of the file doesn't. The same number with other content is held, and a late file for an older day replaces nothing. People see the old rows or the new ones, never half of each.
- **Keep each file byte for byte, until a day that the design names,** also the ones that you send. Why: it's the only proof when numbers disagree. Made again from today's data, it has other prices. It holds people's data, so it belongs on the list in `cache/data/deleting_personal_data.md`.
- **Name the columns that go out, and who may read each one.** Otherwise the next export has every field that somebody adds to the table.
- **Match people by a number, and never by a name.** Why: two people can have one name, and one name can be stored in two ways. When there's only a name, compare it in one form, and store what came. Never use NFKC for that: it makes `52` of 5 squared.

```python
import unicodedata

NOT_SEEN = dict.fromkeys(map(ord, "\u200b\u2060\ufeff\u00ad"))  # not U+200D, which holds signs together


def for_comparing(name: str) -> str:
    """One form for each accented letter, single spaces, and without four of the marks that nobody sees."""
    return " ".join(unicodedata.normalize("NFC", name.translate(NOT_SEEN)).split())
```

## Steps
1. **Plan.** Ask for a file that their program has really written, with made-up people, an umlaut, a euro sign, a zero in front and a line break in a cell. Fill in the page. What a missing row means, how many may be missing, and how much one bad row holds up are questions for the architect.
2. **Build.** Store the bytes first. Check the whole file, then change the data in one transaction. When it's too large for the memory, go through it twice.
3. **Hand over** the page, the counts of a real run, and how to run a day again. The alarm for a file that doesn't come goes out with it (`cache/running/monitoring.md`).

## Tests that prove it

| Try | You should see |
| --- | --- |
| The file from step 1, and a cell with a separator and quotes | Every letter, zero and cent as in theirs |
| The same, cut in the middle, in the last number, and after a whole row | Refused, and yesterday's rows are still there |
| The same twice, then a corrected one | No change, and then only the corrections |
| One bad row, one lone quote, one customer twice | A reason for each, or the file refused. The counts add up |
| An empty day, and a file without half of the customers | No customer is ended, and the second file is held |
| With the mark at the beginning, and in cp1252 | Read, and refused |
| Your export, opened, saved and opened again in the program that they use | The same codes, letters and amounts |

## What a break looks like

| What you see | What has happened |
| --- | --- |
| `\u00c3\u00bc` for `\u00fc`: two odd signs for one letter | UTF-8 was read as cp1252 or Latin-1. `text.encode("cp1252").decode("utf-8")` brings it back. When that ends in an error, it was read as Latin-1: write `"latin-1"` there |
| A letter is gone, or it's `\ufffd` | Somebody read it with `errors=`. Only the file can bring it back |
| It ran for months, and stopped at the first name with `\u00c1` | The same mix-up. cp1252 refuses five bytes, and few letters have them |
| "Column missing", and it's the first one | The mark at the beginning |
| `123` for `00123`, `1.23457E+19`, a day where `MAR1` was | Somebody has saved it in a spreadsheet |
| Everything in one column | Another separator |

## When to push back
- Nobody has said what a missing row means. Bring a file without one customer, and ask whether they are gone.
- The sender can give no last line and no checksum. Bring the file that is cut in its last number. The owner decides whether to live with that.
- One file is meant for a program and for people. Bring it after somebody has saved it in Excel.

## Watch for
- `03/04/27`. The page names the order of day and month. Excel goes by the computer that it runs on.
- What Excel converts. As of December 2026, newer versions ask first when they open a CSV, and each person can switch it off under File > Options > Data. Look there before you explain it to a customer.
- How long such files have to be kept by law isn't covered here. Ask the owner.

## Done when
- The other side has agreed to the page.
- Each row of a file from their program is counted, and what was refused has reached somebody.
- A file that was cut off changed nothing.
- Somebody has opened your export in the program that its reader uses.

## Then open
- `cache/data/schema_evolution.md` when the sender changes the form.
- `subjects/contracts_between_parts.md` for the temporary name of a file that you send.
- `cache/incidents/repair_wrong_data.md` when wrong letters or amounts are stored already.
- `cache/data/money_and_currencies.md` for amounts, `cache/data/times_and_time_zones.md` for days and times, and `cache/data/invoices_as_pdf.md` for an invoice.
