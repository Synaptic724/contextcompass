# Money and currencies: design version

Purpose
- Say which amount was agreed and how every other one follows from it, before somebody asks where a cent went.

Use it when
- "We want to sell in other countries too", or prices should show in the customer's own currency.
- Something gets shared, taxed, discounted or paid back in part.
- A report has to add up sales in several currencies.

Don't use it when
- There is one currency, prices are whole, and nothing gets divided or taxed. Then one line in the design is enough: whole cents.

Ask first
- Ask with real amounts, and write down the answer as an amount.

| Ask | What the answer decides |
| --- | --- |
| "The screen shows 92 euros, and our price is 100 dollars. Which one did the customer agree to?" | The amount that counts. Every other one follows from it |
| "Does each country have a price of its own, or is one price converted?" | A price of its own stays calm, and you carry the risk of the rate. A converted one moves |
| "How long does a converted price hold?" | An offer with an end. After it, the customer sees the new price before they pay |
| "Whose rate, and from which day?" Ask it for the screen, for the payment and for the books | Often three rates. The accountant says which one the books need |
| "Somebody gets 60 dollars back, and the rate has moved since. Who bears the difference?" | Usually you do. The customer gets what they paid |
| "Is the price with tax or without it? Is tax rounded on each line, or once on the sum? Which way does half a cent go?" | Which amount stays fixed, and which total is right. For electronic invoices by the European standard EN 16931, tax is computed once for each tax rate, on the sum |
| "Three people share 100.00. Who pays 33.34?" | The rule for the cent that is left over |
| "Can people pay in cash?" | Whether that payment alone is rounded to the coins that there are |

What it costs
- Each currency brings its own decimals, its own smallest payment, and a line in every report.
- A price list for each country needs somebody who keeps it. A converted price needs a source for the rate, and an answer for the day on which that source is silent.

How it shapes the parts
- One part computes and rounds. Every screen, invoice and report takes its amounts from there.
- The payment company's units stay in the part that talks to it. For the same 10,000 Chilean pesos, one company wants 10000, and another one 1000000.

Rules
- **An amount never stands without its currency.**
- **One amount was agreed. Every other one is computed from it, and stored with its rate, and the day and the source of that rate.** Otherwise nobody can explain it next year.
- **Round once, at a point that the owner has agreed on.** Which way depends on the kind of amount. When Bulgaria changed to the euro, prices were rounded up from half a cent on, and wages always.
- **Parts are stored, and never computed again.** They add up to the total, and a refund takes them as they are.
- **Nobody adds up two currencies.** A report shows one total for each, or converts each one with a rate that it names.

What to write in the design
- One row for each amount that somebody sees, pays or books:

| Amount | Currency | Counts for | Comes from | Rounded | Kept with it |
| --- | --- | --- | --- | --- | --- |
| Price | The customer's | What was agreed | The price list of that country | No | The day of the list |
| Tax | The customer's | The invoice | The sum for each tax rate | Once, half a cent up | The tax rate |
| Received | Yours | The books | The payment company's report | By that company | Its rate and its day |

- In the HLD: the currencies, the payment companies, and who agrees to a new one. A new currency is a design change.
- In the design entry: which amount counts, where it's rounded, and that the parts add up.
- Leave types, columns and the tables of decimals to the developer.

What to look for in a plan
- An amount without a currency, or one total over several.
- "The exchange rate", with no source, no day and no direction.
- Two places that round, or tax for each line on one side and on the sum on the other.
- A refund that is computed again, and not taken from what was stored.
- The number of decimals taken from ISO 4217 alone. Each payment company has a table of its own.

Watch for
- **What tax law, accounting rules and contracts ask for isn't covered here,** and they can settle the rounding, the rate and what an invoice shows. Send those questions to the owner, who asks an accountant, before the first invoice goes out.
- The free daily rate of a central bank. It's fine for "about 92 euros". For payments, the European Central Bank itself advises against it.
- A currency that ends, as Bulgaria's did on 1 January 2026. Old orders keep theirs.

Done when
- For every amount, one sentence says what it follows from, and the owner has agreed with it.
- Somebody has added up a real order by hand, with its tax, its discount and a refund in part, and it fits.

Then open
- `cache/data/numbers_that_disagree.md` for a report over several parts.
- `cache/promises/suppliers.md` for what the payment company promises.
- `cache/data/invoices_as_pdf.md` for the invoice itself, and who makes it.
- `subjects/what_happens_when_it_fails.md` when nobody knows whether a payment went through.
