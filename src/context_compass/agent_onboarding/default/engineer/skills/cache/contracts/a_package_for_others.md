# A package for others: coding version

Purpose
- Change a package that other people install, without breaking their code by surprise.

Use it when
- People outside this repository install the package, and you change, rename or remove something in it.
- You have to say which number the next version gets.
- You want to "just clean up" something that others can call or extend.

Don't use it when
- Everybody who uses it is in this repository. Change it together with all its callers, with `subjects/changing_what_exists.md`.
- It's a web API. Open `cache/contracts/api_design.md`.
- You're about to make a package of a part that always changes together with the rest. Leave it where it is.

What it looks like in code
- The new name does the work. The old one stays, says when it goes, and passes the call on:

```python
import warnings

def price_with_tax(cents: int, percent: int) -> int:
    """Return the price with tax in whole cents. Half a cent is rounded up."""
    return (cents * (100 + percent) + 50) // 100

def gross(cents: int, percent: int) -> int:
    """Old name of price_with_tax(). It stays until 3.0."""
    warnings.warn("gross() goes away in 3.0. Use price_with_tax().", DeprecationWarning, stacklevel=2)
    return price_with_tax(cents, percent)
```

- The next number follows from who breaks. Semantic versioning has three numbers. Take the highest one that any change needs. From 1.4.2:

| Change | Who breaks | Next |
| --- | --- | --- |
| A fix, so that it does what was promised | Nobody | 1.4.3 |
| A new function, or an optional argument that keeps the old behavior | No caller | 1.5.0 |
| An old name is marked as going away, and still works | Nobody | 1.5.0 |
| A new method, or a new argument, on something that others implement, such as a base class for plug-ins | Those who extend it | 2.0.0. If the package asks for it only where it's there, 1.5.0 |
| A rename, a removal, a new required argument, another default, type or format | Those who call it | 2.0.0 |
| The same signature with a weaker promise: another error, another order, a return before the work is done | Those who call it, and nothing warns them | 2.0.0 |
| It accepts what the docs promised to refuse | Those who rely on the refusal | 2.0.0 |
| A new value in what comes back | Those who know only the old ones | 2.0.0. If the docs always said that values may be added, 1.5.0 |

- A 0 in front, such as 0.4.0, tells people that anything may change.

Rules
1. **A promise is more than a name.** It's also the errors, the defaults, the order, the format, and what's finished when a call returns. Say in the docs what people may rely on.
   - Why: callers rely on all of that, and a signature shows little of it.
   - What breaks: the notes say "internal improvement", and an error has a new type.
2. **The number follows from who breaks, not from the size of the change.**
   - Why: people accept a range of versions, and their tools believe the number.
   - What breaks: a small cleanup goes out as 1.4.3, and on Monday everybody's build fails.
3. **Never rename in place.** Add the new form beside the old one, let people move, and remove the old one last.
   - Why: public only means that code can call it. Published means that somebody outside does, and you can't change their code along with yours.
   - What breaks: every caller, on the day they update.
4. **Remove the old form when there's proof that it can go, not because its date has come.** The table below says what counts as proof.
   - Why: a warning informs people. It doesn't mean that they agreed, or that they moved.
   - What breaks: whoever never had a version in which both forms worked.
5. **A version that is out never changes.** A mistake gets a newer version.
   - Why: when a number can move to another file, nobody can tell what they have.
   - What breaks: two people report different faults in "the same" version.
6. **Published isn't installed.** Say in the notes who needs the new version. Ask for the version before you look into a report.
   - Why: a fix helps only those who install it, and old versions stay in use.
   - What breaks: a fault counts as fixed, and people still have it.
7. **Every rule for an extension says who notices when it's broken:** the package on each call, the package when it's plugged in, the tests that you ship for its author, or nobody.
   - Why: otherwise its author hears it from their users.
   - What breaks: Python lets it through. An abstract class refuses only a missing method, and not wrong arguments or results. `isinstance` with a protocol looks only for names.
8. **What exists only once in a program belongs to the program.** Start no main loop, add no log handler except `NullHandler`, and set no signal handler by yourself.
   - Why: two libraries that both set it break each other.

| Who uses the old form | What shows that it can go |
| --- | --- |
| Your own other projects | A search finds no use |
| People you can ask | Their own tests pass on the new version, and they said so |
| People you can't see | Every version that you still support has the new form too, and you said early on how long you support one. It still goes only with the next first number |

Steps
1. Compare with the last version that is out, not with yesterday's code. List each change in names, arguments, defaults, errors, order and formats.
2. For each one, ask who breaks. Look for a way without a break: a second name, or an optional argument that keeps the old behavior. Then choose the number.
3. Write the notes: what changes for whom, why, what to write instead, and when the old form goes.
4. Let a few users try a pre-release with their own tests. Yours can't show how their code uses the package.
5. Hand over the number with its reason, and what nobody checked. Keep the commit, the exact file with its digest (a fingerprint of its bytes), the list of what's in it, and the results of its checks.

Tests that prove it
- The contract tests of the last version, unchanged, on the new code. Each one that fails is a promise that you're about to break.
- The old and the new name give the same answer, and the old one warns.
- A plug-in that was written for the last version still works.
- A sample plug-in outside the package, written from the docs alone, passes the tests that you ship. Did you have to look into the code? Then the docs have a hole.

When to push back
- **The design wants a break under a small number.** Show the old test that fails on the new code. It's fine only while your own team writes every user of the package, and moves them first. Write that exception down. It ends with the first user from outside.
- **The design adds a method to something that others implement.** Show a plug-in of today that stops working.
- **The old form is meant to go now.** Show the version that you still support and that has only the old one.

Watch for
- Numbers that go up by the same step each time, whatever changed.
- A tool that compares names and arguments. It can't see a weaker promise. Only the contract tests can.

Done when
- Each change has an answer to "who breaks?", and the number fits the worst one.
- The old form works, is tested, and says when it goes and what replaces it.

Then open
- `subjects/contracts_between_parts.md`: to write a promise down so that a test can check it.
- `cache/contracts/component_based.md`: when others provide a part that your package calls.
- `cache/practices/release.md`: to publish it.
- `cache/concurrency/python_without_the_gil.md`: people may also run it on Python without the GIL.
- `cache/risk/licenses_of_free_code.md`: before others get it, for the code in it that isn't yours.
