# Describe the tests: docs version

Purpose
- Say what each test really shows, and which promises nobody has shown yet.

Use it when
- You write or update `tests_architecture` or `tests_components`.
- A test is gone, skipped, or expects another result than before.
- Somebody says "it's all green", and concludes that something can't happen.
- There are hundreds of tests, and nobody can say what they protect.

What to write down
- **In `tests_architecture`:** how to run them, what has to be running first, what runs on every change, and what runs later. Then each kind of check that the project has, in the words of this table. After a change, only the lines change that aren't true any more. The promises that no test shows stand with their parts in `tests_components`, and a line here points there.

| What runs | What a pass shows | What stays open |
| --- | --- | --- |
| One rule, called directly | The logic of that rule | Who calls it |
| A part through its edge, with stand-ins | It applies its rules and gives the right replies | Whether the real storage acts like the stand-in |
| A contract test on the fake and the real one | Both keep the listed behavior, refusals included | What isn't listed, and two calls at once |
| The real storage or provider | Its limits, its errors, two requests at once | The wiring, and other writers of the same data |
| The outer layer, with a stub inside | The exact message that clients send becomes the right call, and each result the right reply | Everything inside |
| The whole system from its real entry | The main paths are connected | Most branches, and a provider's real answers |

- **In `tests_components`:** an entry for each part, under the part's own name. Under another name, it has no partner in the other documents. What many tests share, such as a fake supplier, gets entries after them.
- **A line for each promise,** under "Responsibilities": the test, where it goes in, where it reads the result, what is a stand-in, and what stays open.
- **Start from the promises, and not from the tests.** A list made from the tests hides what nobody tested.
- **900 tests aren't a list.** Name those that a promise rests on, and count the others as a group.
- Two of the twelve fields, from a shop:

```text
### Component: Stock
Read at commit 9c41e07.
- Purpose: shows that Stock never gives away more than it has.
- Responsibilities:
  Never more than there is: `test_two_buy_the_last_one`. Goes in at `reserve`, two at once.
    Reads the table, over a new connection. Nothing is a stand-in.
    Open: the nightly import writes the same table.
  A canceled order gives its items back: `test_cancel_returns_items`. Goes in at the web page.
    Reads the stock page. Stand-in: the payment provider. Open: whether the money went back.
  A reservation ends after 30 minutes: NO TEST.
  41 other tests check rounding and sorting. No promise rests on them.
```

- **In a patch that changes an expected result:** the old one and the new one, who decided it, what happens to data that is there already, and the cases that stay the same.

In which words
- **"Shown by" with the name of the test, or "no test".** "Covered" doesn't say what was shown.
- **"Skipped" and "not run" aren't passes,** and a result counts only for its commit.
- **What a pass would show, and not how the last run went.** Results of single runs stay out, except where a rule from outside or the method on the ticket asks for them.
- **"Records what the code does now",** for a test that was made from the code (a characterization test). It doesn't prove that anybody wanted it.

How to compare it with the code
1. List the part's promises, from its design entry and `tests_components_design`. Without a design entry, take them from `src_components`.
2. Open a test before you say what it shows. Its name proves nothing.
   - Does it use the way in that people use?
   - Is the expected result typed in, or worked out by the code?
   - Does it read what was saved, or only the reply?
   - Has each fake passed the same tests as the real one?
3. Ask which wrong code would still pass. With one customer and an empty shop, nearly any does.
4. Count conditions, and not tests. A promise with two conditions needs both shown.
5. When a change touches tests, compare the list that the test runner collects with the document. Listing the tests isn't running them, so you may do that yourself. Nothing else watches these paths, because the graph only knows the source.
6. When it has to be run to be known, run it yourself when that's harmless, and otherwise ask whoever builds. Say which commit it was.

What a break looks like
- An expected result has changed, and nobody decided it. Only a change in the design changes one.
- A test is gone, and its promise still stands.
- A test has been skipped for weeks.
- A fake was never held against the real one.
- A promise has a test only where a stand-in keeps it.
- **What happens next:** mark it on the line of its promise, and open a ticket for the missing test. For a result that nobody decided, open the design entry too, when there is one. When the design is right and the code breaks it, it's a defect. When the design doesn't fit, or nobody can say which side is right, ask whoever decides the design.
- **What may go:** a test of a private choice goes with that choice. A test of a promise stays for as long as the promise does.

Watch for
- **"All green, so two people can't buy the last one."** Ask first which tests ran, because the slow ones often run later. Then: examples can disprove a "never", but they can't establish it. That also takes a guard that every writer goes through. So look for a test with two at once on the real storage, and then for every other writer.
- **A stand-in from the same hand as the code.** It shares the mistake, and the test passes. Ask what it was compared with.

Done when
- Every promise has its line: a test that you've opened, or "no test".
- Every part has the same name as in `src_components`.
- The owner has the list of promises without a test.
- Whoever writes the tests has confirmed the lines, or they say that nobody has.

Then open
- `subjects/compare_code_with_a_design.md` when a test expects what the design forbids.
- `cache/construction/test_driven.md` when the design entry names test-driven development.
- `cache/risk/outside_rules.md` when a law, a contract or a standard wants to see the proof.
