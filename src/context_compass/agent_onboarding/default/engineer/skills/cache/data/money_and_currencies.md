# Money and currencies: coding version

Purpose
- Round, split, convert and send amounts so that every cent has a place, and nobody gets charged a hundred times too much.

Use it when
- An invoice is one cent off.
- You are about to divide an amount: a discount over several lines, a bill among three people, half a month.
- You send an amount to a payment service, or read one from it.
- A second currency comes into the code, such as yen.

Don't use it when
- There is one currency, and amounts are only added and compared. Whole cents in an integer are enough.
- Two totals differ by whole orders. That's `cache/data/numbers_that_disagree.md`.
- It's about how an amount looks in a language. That's `cache/screens/several_languages.md`.

What it looks like in code

**Split the total, so that the parts add up.** What is left over goes to the largest remainders, and then in order:

```python
def split(total: int, weights: list[int]) -> list[int]:
    """Whole cents in proportion to the weights. The parts always add up to the total."""
    whole = sum(weights)
    if whole <= 0 or min(weights) < 0:
        raise ValueError("no weight may be negative, and one has to be above zero")
    parts = [total * weight // whole for weight in weights]
    order = sorted(range(len(weights)), key=lambda i: (-(total * weights[i] % whole), i))
    for i in order[: total - sum(parts)]:
        parts[i] += 1
    return parts

assert split(100, [1, 1, 1]) == [34, 33, 33]
assert split(500, [1999, 999, 999]) == [250, 125, 125]  # a discount of 5.00 over three lines
```

**Send what this service counts in,** and stop at a currency that nobody has looked up:

```python
from decimal import Decimal

ADYEN = {"EUR": 2, "JPY": 0, "CLP": 2, "IDR": 0}  # from the service's own page, read in December 2026

def smallest_units(amount: Decimal, currency: str, decimals: dict[str, int]) -> int:
    """The whole number that a service expects for this amount."""
    units = amount.scaleb(decimals[currency])
    if units != units.to_integral_value():
        raise ValueError(f"{amount} {currency} has more decimals than the service takes")
    return int(units)

assert smallest_units(Decimal("10.99"), "EUR", ADYEN) == 1099
assert smallest_units(Decimal("10000"), "CLP", ADYEN) == 1_000_000
```

**ISO 4217 says how many decimals a currency has. Each payment service has a table of its own, and that one counts.** As of December 2026, this is what you send for 10,000 of each:

| | Decimals in ISO 4217 | Stripe | Adyen | PayPal |
| --- | --- | --- | --- | --- |
| Yen (JPY) | None | `10000` | `10000` | `"10000"` |
| Chilean pesos (CLP) | None | `10000` | `1000000` | Not on its list |
| Icelandic kronur (ISK) | None | `1000000` | `1000000` | Not on its list |
| Rupiah (IDR) | 2 | `1000000` | `10000` | Not on its list |
| Forint (HUF) | 2 | `1000000` | `1000000` | `"10000"` |

Dinars from Kuwait have three. Don't take the number from a formatter for screens. It shows forints and rupiah without decimals. Inside your own program, each currency has one number of decimals. Only the code that talks to a service knows that service's table.

Rules
- **An amount never stands without its currency,** in a type, a table or JSON. 500 is five dollars, or 500 yen. Adding two different ones raises an error.
- **An amount stays exact on its whole way.** It breaks where it goes through something else:

| Where | What goes wrong | Do |
| --- | --- | --- |
| Python | `int(19.99 * 100)` is 1998 | Make a `Decimal` from text |
| A form or a file | `Decimal` also takes `NaN`, `1e3` and `1_000` | Check the pattern first |
| PostgreSQL | `numeric(12, 2)` rounds extra digits without a word. `NaN` counts as greater than any number, so `amount >= 0` lets it in. The type `money` depends on a setting | Round before you save. Give the check an upper limit too |
| SQLite | `DECIMAL(10, 2)` holds a floating-point number | Whole cents |
| JSON | Most readers make a fraction a floating-point number | Send a whole number, or decimal text. In Python, read with `parse_float=Decimal` |

- **Round once, at a point that the owner has agreed on,** and write the way into the code. The defaults differ. 0.125 becomes 0.12 in Python, and 0.13 in PostgreSQL and MySQL. `Math.round` in JavaScript makes 3 of 2.5, and -2 of -2.5. So say it: `quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)`.
- **Tax is computed for each line, or once for each tax rate, as the design says.** Three lines of 0.99 at 19% give 0.57 or 0.56. An electronic invoice by the European standard EN 16931 has one amount for each rate, computed on the sum. To show that tax on the lines, spread it with `split`. When a tax service computes it, take over its result.
- **With tax included, the price stays.** Compute the tax, round it, and subtract it: 79.20 at 19% is 12.65 tax and 66.55 net. Going up again from 66.55 gives 79.19.
- **A price for one unit may have more decimals than the currency,** such as for electricity. Round the line, and not the price.
- **Parts are stored, and never computed again.** A refund takes the stored parts with a minus. `split(-100, [1, 1, 1])` gives -33, -33, -34, which isn't the payment turned around.
- **One amount was agreed. Every other one is computed from it, and stored with its rate, and the day and the source of that rate.** With today's rate, an old order changes every morning.
- **A rate has a direction. Keep all its digits, and divide to go back.** 100,000 lev at 1.95583 are 51,129.19 euros. Multiplied by the rounded inverse 0.51129, they are 51,129.00.
- **Nobody adds up two currencies.** A report shows one total for each, or converts each one with a rate that it names.
- **A refund gives the customer what they paid, in their currency.** Your account pays at the new rate: 60 dollars came in as 52.80 euros, and went out as 51.60. The difference gets a line of its own, and isn't a fault.

Steps
1. List the amounts that your piece touches. Which one was agreed, and which ones follow from it? When the design doesn't say, ask the architect. The rounding isn't yours to choose either.
2. For each payment service and each currency, look up the decimals, the smallest and the largest payment, and whether paying out has other rules. Stripe pays out forints only in whole ones.
3. When you hand over, name each place that rounds, and each table of decimals with the day on which you read it.

Tests that prove it
- A currency without decimals, one with three, and each one that your payment service counts in its own way.
- Half a cent, with a plus and with a minus, in the program, in the database and on the screen.
- For random totals and weights, the parts add up (`cache/construction/tests_that_make_up_cases.md`).
- The refunds of all parts, added up, are the payment.
- The rate changes after the order, and the order still shows the same amounts.
- `NaN`, `1e3`, and three decimals in euros are refused.
- One payment for each new currency in the service's test place. Read the amount on the service's own page, and not in your log.

What a break looks like

| What you see | What is wrong |
| --- | --- |
| Payments in one currency are a hundred times too high, or too low | The decimals came from ISO, from a formatter, or from another service |
| An invoice and its payment differ by one cent | Two places round, each in its own way |
| The lines don't add up to the total | Each line was rounded, and the total was computed by itself |
| A total of 1,250 from euros and yen | Added without looking at the currency |

When to push back
- The design has tax for each line, and the tax service computes it on the sum. Bring one real order with both results.
- The design says "at the current rate", and not whose, from which day, or who bears the difference after a refund.

Watch for
- What tax law and the accountant want isn't covered here, and it can settle the rounding. Send the question to the owner before the first invoice goes out.
- The daily rate of a central bank. It's for information, and the banks say so themselves. What really arrived stands in the payment service's settlement report.
- A rate between smallest units. For yen to US dollars, Stripe shows 0.64, and not 0.0064.
- Cash. Where the smallest coins are gone, the usual advice is to round only what is paid in cash, and after tax. The difference gets its own field.
- A currency that ends. Bulgaria has paid in euros since 1 January 2026, and older rows keep the lev.

Done when
- Each place that rounds is one that the design names, and it names its way in the code.
- The parts of every total add up, and so do the refunds.
- For each payment service, the decimals come from its own page, with the day on which somebody read them.

Then open
- `cache/failure/idempotency_keys.md` before anything can pay twice.
- `cache/objects/adapter.md` to keep a service's units out of the rest of the code.
- `cache/data/numbers_that_disagree.md` when a report still doesn't match.
- `cache/incidents/repair_wrong_data.md` when wrong amounts have gone out.
- `cache/data/invoices_as_pdf.md` for the invoice as a file.
