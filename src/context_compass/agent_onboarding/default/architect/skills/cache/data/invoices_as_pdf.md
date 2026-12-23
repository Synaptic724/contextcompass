# An invoice as a PDF: design version

Purpose
- Settle what counts as the invoice, who makes it, and how a mistake is corrected, before the first one goes out.

Use it when
- "The customer's company refuses our PDF."
- "Can't we just mail them a PDF?", and the customers are companies or public offices.
- The design has to say who makes the invoices.
- "The address on the invoice is wrong. Can't you just change it?"

Don't use it when
- All customers are private people, and the payment service makes the receipts. One line in the design is enough.
- It's about tax and rounding: `cache/data/money_and_currencies.md`.

**A PDF is a picture. An e-invoice is data that a program can read.** In the EU, the standard EN 16931 says what stands in it. A company that has to take data may refuse the finest PDF.

Ask first

| Ask the owner | What the answer decides |
| --- | --- |
| "Are the customers private people, companies or public offices? In which countries, and where is your company?" | Whether a PDF is enough |
| "What exactly did they write when they refused it?" | Often it names the form, the network or a missing number |
| "Which accounting program do you use? Can it make the invoices?" | Whether you build anything |
| "Who tells you what an invoice needs, such as a tax adviser?" | Who answers the next two |
| "One series of numbers, or several? May one be missing?" | How numbers are given. The British tax office accepts a gap that you can explain, and the German rules don't ask for a series without gaps. Other countries may ask for one |
| "How long are they kept, and where?" | The store, and its end date |

**This skill doesn't say what the law asks.** The official answer stands with the country's tax office. The European Commission's "eInvoicing Country Factsheets" are a good start. Each says whether the country has verified it. Four examples, as of December 2026, for invoices between companies in one country:

| Country | What the official pages say |
| --- | --- |
| Belgium | Data since 1 January 2026. A mailed PDF isn't enough |
| Germany | All have to receive data since 2025. Paper, or a PDF that the receiver agrees to, may go out until the end of 2026, and until the end of 2027 from sellers with at most 800,000 euros of turnover in the year before. After that, only up to 250 euros, or from small businesses that the law frees from this tax |
| France | All have to receive since 1 September 2026, and the big ones send. Companies with fewer than 250 people send from 1 September 2027, unless they have both over 50 million euros of turnover and over 43 million on the balance sheet |
| Poland | Through the state's system KSeF. The last ones join on 1 January 2027 |

What goes out

| Form | What it is | What counts |
| --- | --- | --- |
| PDF | A picture | The picture |
| ZUGFeRD, or Factur-X | A PDF with the data inside | In Germany the data, since 2025. A picture that differs can count as a second invoice. Ask for every other country |
| XRechnung, Peppol | Data alone. Peppol is a network. XRechnung also goes by mail or through a portal | The data. A PDF beside it only helps people to read |

Who makes it

| Way | Fits when | What it costs |
| --- | --- | --- |
| **The accounting system** | There is one. The plain way | Your software hands over orders, and gets the number and the file back |
| **An invoice service** | Data is needed, and nothing makes it yet | A supplier, and its price. A payment service may make only the PDF |
| **Your own** | A PDF is enough, or no other way fits | Somebody follows the rules for years. In 2026 alone, ZUGFeRD had three new versions, and EN 16931 a new edition |

Rules
The developer has them in the same words.
- **One order has one invoice, however often somebody clicks.** With a deposit or several deliveries, say what gets one instead, such as each delivery.
- **What went out never changes: the file, its number, its date and its amounts.** The file is stored, and never made again from today's data.
- **A mistake gets a new document with a number of its own, which names the old one.** Who may do that, and whether it's a credit note or a corrected invoice, the owner asks the adviser. Peppol takes a "corrected invoice" only within Germany or within Slovakia.
- **The picture and the data come from the same record.**

What to write in the design
- HLD: who makes the invoices, for which countries and customers, in which form, and who watches for new rules.
- Design entry: the four rules, the moment at which an invoice becomes final, who may correct one, and until when files are kept.
- "Open", with a name, for each question that the adviser has. Until it's answered, no invoice goes to that country.

What to look for in a plan
- An "edit" button for an invoice that is out, or a download that makes the file again.
- The number is given before the order is settled, or by the program that draws the page.
- "It's a PDF, so it's ZUGFeRD", with no check by its rules.

Watch for
- Days and versions in this skill get old. Look them up again.

Done when
- The owner has named the form for each kind of customer, and who confirmed it.
- The first real invoice in each form has passed its checker, and the customer's company has taken it.

Then open
- `cache/risk/outside_rules.md` once there is a text of law.
- `cache/existing/which_one_fits_make_buy_or_reuse.md` and `cache/promises/suppliers.md` for a service.
- `cache/data/deleting_personal_data.md` for names that have to stay.
