# An invoice as a PDF: coding version

Purpose
- Make an invoice that looks right on the customer's paper, with every letter and cent, and that never changes once it's out.

Use it when
- "We need the invoice as a PDF." Or a receipt, or a delivery note.
- A customer's name has a box or a dot where a letter should be.
- The total stands alone on the last page, or on every page.
- "I clicked twice, and now there are two invoices."
- An old invoice, downloaded again, shows the new address.

## Don't use it when
- A service or the accounting system makes it. Store its file, and rules 2 and 3 still hold.
- People only print a page for themselves. A print style is enough.
- An amount is a cent off: `cache/data/money_and_currencies.md`.
- Nobody has said whether the customers need data and not a picture. Ask the architect before you build.

## The ways to make one
As of December 2026:

| Way | On the server | Pages, tags, archive | What a stranger's text can do |
| --- | --- | --- | --- |
| **A service or the accounting system**, such as Stripe or Odoo | Nothing | Theirs. Ask whether it also makes the data. Stripe doesn't | Their concern |
| **HTML in a browser without a window**, such as Playwright | The browser, its system packages, your fonts | CSS. "Page 2 of 3" since Chrome 131. Tags only with `tagged=True`. No PDF/A | Runs scripts, loads addresses. Reads files when the page itself was opened as a file |
| **HTML without a browser**, such as WeasyPrint 70 | Pango, your fonts | CSS. Tags, PDF/A and PDF/UA on request | Loads addresses and files, runs no script |
| **Drawn from code**, such as ReportLab 5 or fpdf2 2.9 | A package, your fonts | You place everything. ReportLab repeats a heading only with `repeatRows=1`. fpdf2 writes PDF/A | Little. ReportLab loads pictures only from hosts on your list, since 5.0 |
| **Typesetting**, such as Typst 0.15 | One program, your fonts | Repeats headings. Tags by default, PDF/A and PDF/UA-1 on request | Reads only inside its folder |

Take HTML when you already know it, and drawing for a small receipt. Don't start with wkhtmltopdf. It's archived. A delivery note or a receipt takes the same way, mostly without the data.

## What it looks like in code
**In HTML, the totals are rows of the same table,** in one group with the last two lines:

```html
<table><thead><!-- one low row --></thead>
<tbody><!-- all lines but the last two --></tbody>
<tbody class="end"><!-- the last two lines, net, tax, total --></tbody></table>
```

```css
@page { size: A4; margin: 20mm; @bottom-right { content: "Page " counter(page) " of " counter(pages); } }
tr, .end { break-inside: avoid; }
td.name { overflow-wrap: anywhere; }
td.amount { text-align: right; white-space: nowrap; font-variant-numeric: tabular-nums; }
```

Measured in Chrome 159. With this group, invoices of 1 to 210 lines were right. Without it:

| You write | The customer gets |
| --- | --- |
| No page size | US Letter. Playwright also needs `prefer_css_page_size=True` |
| The heading as an ordinary row, or higher than a quarter of the page | No heading from page 2 on |
| The total in `<tfoot>` | The total on every page |
| The total in a block below, with `break-before: avoid` | Fine on two pages. From the third on, it can stand alone |
| Rows that may break | A name of three lines or more, cut in two |
| A long code without a space | The amounts are pushed off the paper |
| `overflow-wrap: anywhere` on every cell | Ordinary words cut in two in narrow columns |

**The check for every invoice in your tests.** It ran with PyMuPDF 1.27, which is under the AGPL or a paid license (`cache/risk/licenses_of_free_code.md`):

```python
import unicodedata

import pymupdf


def plain(text: str) -> str:
    """One form for both sides, only for tests. A PDF gives back joined letters, other spaces and broken lines."""
    return "".join(unicodedata.normalize("NFKC", text).split())


def faults(pdf: bytes, names: list[str], articles: list[str], heading: str, total: str) -> list[str]:
    """What the customer would complain about. No article is part of another one, and total has its label with it."""
    found: list[str] = []
    pages: list[str] = []
    with pymupdf.open(stream=pdf, filetype="pdf") as document:
        for number, page in enumerate(document, start=1):
            pages.append(plain(page.get_text()))
            if any(glyph[1] == 0 for span in page.get_texttrace() for glyph in span["chars"]):
                found.append(f"page {number}: a box in place of a letter")
            loose = [font[3] for font in page.get_fonts() if font[1] == "n/a" and font[2] != "Type3"]
            found += [f"page {number}: {name} isn't embedded" for name in loose]
            if plain(heading) not in pages[-1] and any(plain(article) in pages[-1] for article in articles):
                found.append(f"page {number}: no heading over the columns")
    for text in names + articles:
        if not any(plain(text) in page for page in pages):
            found.append(f"{text}: missing, or cut in two")
    with_total = [page for page in pages if plain(total) in page]
    if len(with_total) != 1:
        found.append(f"the total stands on {len(with_total)} pages")
    elif plain(articles[-1]) not in with_total[0]:
        found.append("the total stands alone")
    return found
```

`faults` reads only the text. It misses a line without its amount, or a footer over the lines, and it refuses a good name in Arabic or Hebrew with digits in it.

## Rules
1. **One order has one invoice, however often somebody clicks.** The number, the date, names, addresses, amounts and tax go into a record in one transaction, unique for the order. With a deposit or several deliveries, it's unique for whatever gets an invoice in the design. The second click gets the first invoice. Breaks: two numbers for one sale.
2. **What went out never changes: the file, its number, its date and its amounts.** Store the bytes, and hand out those on every download. Why: made again, it has other bytes. Two runs a second apart differed in their dates, and a new font or browser moves the lines.
3. **A mistake gets a new document with a number of its own, which names the old one.** It takes the stored amounts. Breaks: two papers with one number, and nobody knows which one was booked.
4. **When making the file fails, make it again from the record, with the same number.** A database sequence loses numbers when a transaction fails. If the design allows no gap, a counter row in the same transaction gives them.
5. **The picture and the data come from the same record.** Why: in Germany the data counts when they disagree, and the customer reads the picture.
6. **Bring your fonts along, by name, and embed them.** Name them on `html`, because the page number doesn't take the font of `body`. Why: a viewer has only 14 of its own, with Western letters, and the server has others than your computer. PyMuPDF's `insert_text` wrote a dot for a Polish letter and for the euro sign, without an error, although its own `has_glyph` had said yes. For Arabic, the way has to join letters and go from right to left.
7. **Names are text.** Escape them, and give the program that makes the PDF no network, no `file:`, no keys, and limits on time and memory. Breaks: a customer called `<iframe src=...>` got a file from the disk and an inside page into the PDF.

## When it carries data, or goes into an archive
- **ZUGFeRD and Factur-X** are one thing: a PDF/A-3 with `factur-x.xml` in it. In Germany, the profiles MINIMUM and BASIC WL aren't full invoices. **XRechnung and Peppol** are data without a PDF.
- **Check the data with the rules of its own form,** in your build: EN 16931, and then those of XRechnung, Peppol or ZUGFeRD. They change about twice a year. Run the checker yourself, because a public page gets to see your customers.
- **A tax of zero has a kind.** "Exempt", "reverse charge", an export and a sale to another EU country need a reason, and "zero rated" must have none, or the check fails.
- **PDF/A is a promise that veraPDF checks.** What a browser prints isn't PDF/A.
- **For a screen reader,** use real table headings, `lang` and a `<title>`. veraPDF finds only what a machine can see, so somebody has to listen once.

## Tests that prove it

| Try | You should see |
| --- | --- |
| 1, 30 and 200 lines, a name of eight lines, a code of 120 letters | `faults` is empty |
| Names in Polish, Serbian, Chinese and Arabic, made on the server | `faults` is empty |
| A refund with a minus, and a tax of zero | Whole amounts under each other |
| Two clicks at once, and a crash before the file is stored | One number, one file |
| The customer moves, then somebody downloads the old invoice | The same bytes |
| A name with `<img src="file:...">` | The name as text |
| A new version of the renderer | The same pictures of the pages, or a person has looked |

Print one, too.

## When to push back
- "Just correct the PDF." Bring rule 3.
- The design says PDF, and a customer's company wants data. Bring its refusal.

## Watch for
- `1 234,50` with ordinary spaces breaks over lines. Some fonts have no digits of equal width, such as Georgia.
- A font has a license too. Not every one may go into a file that you send.
- What a law asks of an invoice, and how long it's kept, isn't covered here. Put the question on the ticket, for the owner.

## Done when
- `faults` is empty for files from the server, and a stored file comes back byte for byte.
- When there's data, its checker passes in the build.

## Then open
- `cache/failure/idempotency_keys.md` for the second click.
- `cache/failure/mail_that_arrives.md` to send it.
- `cache/data/deleting_personal_data.md` for the names in stored files.
